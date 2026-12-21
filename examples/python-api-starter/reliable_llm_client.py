#!/usr/bin/env python3
"""
面向非专业后端开发者的 Python 最小生产级大模型 API 客户端模板

集成 4 项工程护栏：
1. Pydantic v2 强结构化校验：不仅检查是否为合法 JSON，更严格校验字段名、枚举值、长度与类型；
2. 401 / 429 / 503 分类退避重试：
   - 400 / 401 / 403 / 404 / 422 立即失败（禁止盲目重试）；
   - 429 / 502 / 503 / 504 与瞬时网络异常受控指数退避 + 随机抖动，并优先尊重 Retry-After 响应头；
3. 单批预算上限硬熔断（BatchBudgetGuard）：请求次数上限 + 累计估算费用上限双保险；
4. 幂等键本地账本（IdempotencyStore + Idempotency-Key）：重跑脚本时自动跳过已成功条目，防重复扣费；
5. 流式防首包 15 秒断连：开启 stream=True，拆分 connect/read 超时，跳过思考帧与空保活帧并拦截中途 error 帧。

依赖安装：
    pip install -r requirements.txt

运行前通过环境变量注入密钥（严禁将真实密钥硬编码进源码或提交 Git）：
    export LLM_BASE_URL="https://aiapio.com/v1"
    export LLM_API_KEY="<YOUR_API_KEY>"
    export LLM_MODEL="deepseek-v4.1-flash"
    python3 reliable_llm_client.py
"""

from __future__ import annotations

import hashlib
import json
import os
import random
import sys
import time
from pathlib import Path
from typing import Literal

import httpx
from pydantic import BaseModel, Field, ValidationError

# 1) 基础配置：以标准 OpenAI 兼容端点 https://aiapio.com/v1 为例（可无缝切换至任意兼容网关）
API_BASE_URL = os.getenv("LLM_BASE_URL", "https://aiapio.com/v1").rstrip("/")
API_KEY = os.getenv("LLM_API_KEY", "<YOUR_API_KEY>")
MODEL_ID = os.getenv("LLM_MODEL", "deepseek-v4.1-flash")


class RetryableHTTPError(RuntimeError):
    """表示可受控退避重试的 HTTP 瞬时异常（如 429 / 502 / 503 / 504）。"""

    def __init__(self, message: str, wait_seconds: float | None = None) -> None:
        super().__init__(message)
        self.wait_seconds = wait_seconds


# 2) Pydantic v2 业务结构化输出契约（字段缺失、类型错或枚举越界一律拦截）
class TicketSummary(BaseModel):
    category: Literal["billing", "technical", "account", "other"]
    urgency: Literal["low", "medium", "high"]
    summary: str = Field(..., min_length=5, max_length=120)
    needs_human_review: bool


# 3) 单批预算上限熔断器（请求次数 + 累计预估费用双保险）
class BatchBudgetGuard:
    def __init__(self, max_requests: int = 20, max_cost_rmb: float = 5.0) -> None:
        self.max_requests = max_requests
        self.max_cost_rmb = max_cost_rmb
        self.used_requests = 0
        self.estimated_cost_rmb = 0.0

    def check_before_call(self, est_single_cost_rmb: float) -> None:
        if self.used_requests + 1 > self.max_requests:
            raise RuntimeError(f"触发单批请求上限熔断：{self.max_requests} 次")
        if self.estimated_cost_rmb + est_single_cost_rmb > self.max_cost_rmb:
            raise RuntimeError(
                f"触发单批预算上限熔断：预计累计 "
                f"{self.estimated_cost_rmb + est_single_cost_rmb:.4f} 元 > 上限 {self.max_cost_rmb:.2f} 元"
            )

    def record(self, actual_or_est_cost_rmb: float) -> None:
        self.used_requests += 1
        self.estimated_cost_rmb += actual_or_est_cost_rmb


# 4) 本地轻量幂等账本：脚本中断后重跑自动跳过已成功条目，避免重复扣费
class IdempotencyStore:
    def __init__(self, path: str = ".idempotency_ledger.json") -> None:
        self.path = Path(path)
        self.data: dict[str, dict] = (
            json.loads(self.path.read_text("utf-8")) if self.path.exists() else {}
        )

    def get(self, key: str) -> dict | None:
        return self.data.get(key)

    def save(self, key: str, value: dict) -> None:
        self.data[key] = value
        self.path.write_text(
            json.dumps(self.data, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )


def build_idempotency_key(biz_id: str, payload_text: str) -> str:
    digest = hashlib.sha256(f"{biz_id}:{payload_text}".encode("utf-8")).hexdigest()[:24]
    return f"idem-{biz_id}-{digest}"[:128]


def parse_retry_after(header_value: str | None) -> float | None:
    if not header_value:
        return None
    stripped = header_value.strip()
    try:
        seconds = float(stripped)
        return max(0.0, min(60.0, seconds))
    except ValueError:
        return None


def call_structured_streaming(
    biz_id: str,
    user_text: str,
    guard: BatchBudgetGuard,
    store: IdempotencyStore,
    est_cost_rmb: float = 0.02,
    max_retries: int = 3,
) -> TicketSummary:
    if API_KEY == "<YOUR_API_KEY>" or not API_KEY.strip():
        raise ValueError("请先通过环境变量 LLM_API_KEY 配置有效密钥，切勿将真实密钥明文写入源码")

    idem_key = build_idempotency_key(biz_id, user_text)
    cached = store.get(idem_key)
    if cached:
        return TicketSummary.model_validate(cached["result"])

    guard.check_before_call(est_cost_rmb)

    # 关键：拆分连接超时与单块读超时，避免推理模型首包 >15 秒时被客户端误杀断连
    timeout = httpx.Timeout(connect=10.0, read=120.0, write=30.0, pool=10.0)
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "Idempotency-Key": idem_key,
    }
    body = {
        "model": MODEL_ID,
        "stream": True,
        "stream_options": {"include_usage": True},
        "temperature": 0.1,
        "response_format": {"type": "json_object"},
        "messages": [
            {
                "role": "system",
                "content": (
                    "你是工单分类助手。只输出合法 JSON 对象，禁止 Markdown 代码块与多余解释。"
                    "字段：category(billing|technical|account|other), urgency(low|medium|high), "
                    "summary(5-120字中文摘要), needs_human_review(布尔值)。"
                ),
            },
            {"role": "user", "content": user_text},
        ],
    }

    last_err: Exception | None = None
    for attempt in range(max_retries + 1):
        try:
            chunks: list[str] = []
            finish_reason: str | None = None
            request_id = ""

            with httpx.Client(timeout=timeout) as client:
                with client.stream(
                    "POST",
                    f"{API_BASE_URL}/chat/completions",
                    headers=headers,
                    json=body,
                ) as resp:
                    request_id = resp.headers.get("X-Request-Id", "")
                    if resp.status_code in (400, 401, 403, 404, 422):
                        detail = resp.read().decode("utf-8", errors="ignore")[:300]
                        raise RuntimeError(
                            f"不可重试错误 HTTP {resp.status_code} (req={request_id}): {detail}"
                        )
                    if resp.status_code in (429, 502, 503, 504):
                        wait_s = parse_retry_after(resp.headers.get("Retry-After"))
                        detail = resp.read().decode("utf-8", errors="ignore")[:200]
                        raise RetryableHTTPError(
                            f"可退避错误 HTTP {resp.status_code} (req={request_id}): {detail}",
                            wait_seconds=wait_s,
                        )
                    resp.raise_for_status()

                    for line in resp.iter_lines():
                        if not line or not line.startswith("data:"):
                            continue
                        data_str = line[5:].strip()
                        if data_str == "[DONE]":
                            break
                        event = json.loads(data_str)
                        if "error" in event:  # 拦截流式 HTTP 200 后的中途报错帧
                            raise RuntimeError(
                                f"流式中途错误 (req={request_id}): {event['error']}"
                            )
                        choices = event.get("choices") or []
                        if not choices:
                            continue
                        delta = choices[0].get("delta") or {}
                        if delta.get("content"):  # 自动跳过 reasoning_content 思考帧与空保活帧
                            chunks.append(delta["content"])
                        if choices[0].get("finish_reason"):
                            finish_reason = choices[0]["finish_reason"]

            if finish_reason not in ("stop", None):
                raise ValueError(
                    f"响应未正常收尾 finish_reason={finish_reason} (req={request_id})"
                )

            raw_json = "".join(chunks).strip()
            if not raw_json:
                raise ValueError(f"流式结束但未收到有效正文内容 (req={request_id})")

            validated = TicketSummary.model_validate_json(raw_json)
            guard.record(est_cost_rmb)
            store.save(
                idem_key,
                {
                    "biz_id": biz_id,
                    "request_id": request_id,
                    "result": validated.model_dump(),
                },
            )
            return validated

        except RetryableHTTPError as exc:
            last_err = exc
            if attempt >= max_retries:
                break
            backoff = min(30.0, (2 ** attempt) + random.uniform(0.3, 1.0))
            sleep_s = exc.wait_seconds if exc.wait_seconds is not None else backoff
            time.sleep(sleep_s)
        except (httpx.TimeoutException, httpx.TransportError) as exc:
            last_err = exc
            if attempt >= max_retries:
                break
            sleep_s = min(30.0, (2 ** attempt) + random.uniform(0.3, 1.0))
            time.sleep(sleep_s)
        except (ValidationError, json.JSONDecodeError) as exc:
            # 校验失败只计入已发生费用并立即拦截，严禁脏数据写入下游业务库
            guard.record(est_cost_rmb)
            raise ValueError(f"结构化输出校验未通过，已拦截写入：{exc}") from exc

    raise RuntimeError(f"超过最大重试次数({max_retries})仍失败：{last_err}")


if __name__ == "__main__":
    if API_KEY == "<YOUR_API_KEY>" or not API_KEY.strip():
        print(
            "提示：请先设置环境变量 LLM_API_KEY 后再执行实际调用。\n"
            "示例：\n"
            '  export LLM_BASE_URL="https://aiapio.com/v1"\n'
            '  export LLM_API_KEY="<YOUR_API_KEY>"\n'
            '  export LLM_MODEL="deepseek-v4.1-flash"\n'
            "  python3 reliable_llm_client.py",
            file=sys.stderr,
        )
        sys.exit(1)

    budget_guard = BatchBudgetGuard(max_requests=10, max_cost_rmb=2.0)
    idem_store = IdempotencyStore()
    sample = call_structured_streaming(
        biz_id="ticket-20261221-001",
        user_text="昨天在开放平台生成了 3 段视频，有一段超时报错，想核对是不是只扣了成功那两段的费用。",
        guard=budget_guard,
        store=idem_store,
    )
    print(sample.model_dump_json(indent=2))
