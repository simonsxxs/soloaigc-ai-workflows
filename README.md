<div align="center">

# 🧭 SoloAIGC 中文 AI 实战路径与工作流模板库

**收藏夹躺了 100 篇碎片教程，却还没跑通第一条 AI 短剧、一套过审商拍图或一个不崩的模型 API？用这套免费开源中文实战库，7 天跑通完整交付闭环！**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v0.2.0-22c55e?style=flat-square)](https://github.com/simonsxxs/soloaigc-ai-workflows/releases)
[![Tutorials](https://img.shields.io/badge/Chinese_Tutorials-58-06b6d4?style=flat-square)](https://soloaigc.com/learn)
[![Learning Paths](https://img.shields.io/badge/Project_Paths-6-8b5cf6?style=flat-square)](https://soloaigc.com/paths)
[![SoloAIGC Portal](https://img.shields.io/badge/Free_Portal-soloaigc.com-10b981?style=flat-square)](https://soloaigc.com/)
[![AIAPIO Workbench](https://img.shields.io/badge/Multi--Model_API-aiapio.com-f97316?style=flat-square)](https://aiapio.com/)

[🔥 痛点直击](#-为什么大多数人学-ai-一直停留在收藏吃灰) · [📦 开箱模板](#-仓库目录与开箱模板清单) · [🗺️ 6 条实战路径](#-一6-条项目制学习路径按交付目标认领) · [📚 58 篇全目录](#-二全部-58-篇中文实操教程完整目录按专题索引) · [🌐 English Summary](#-english-summary)

</div>

---

## 🔥 为什么大多数人学 AI 一直停留在“收藏吃灰”？

- **教程全是单点炫技，拼不成成品**：看了一堆提示词技巧，但一到真要做 1 分钟 AI 短剧，剧本、分镜、角色一致性、图生视频、配音对口型、剪辑合轨全断档；
- **商拍和办公没有验收标准**：全靠“看着还行”碰运气，一换批商品图就变形偏色，AI 整理的表格连合计数都不敢直接发给老板；
- **第一次调模型 API 踩满暗坑**：401/429/503 乱重试、长输出 15 秒断连、JSON 字段随机漏缺、没设预算熔断一夜跑飞账单。

**[SoloAIGC](https://soloaigc.com/) + 本开源模板库把“看教程”直接变成“照表交付”：**
- **6 条项目制闭环路径 × 58 篇免费中文分步实操教程**：每一课都讲清输入、步骤、验收标准与避坑边界；
- **开箱即用制片 & 工程模板**：AI 短剧 1 分钟分镜表 CSV/Markdown、先声后画 8 项验收表、电商商拍 6 图冒烟矩阵 + 十点量化验收表、Python 3.10+ 最小生产级大模型 API 客户端模板；
- **单账号一站式配套实操**：教程中涉及多模型对话、生图、图生视频与 API 实战时，可直接在配套关联平台 **[AIAPIO](https://aiapio.com/)**（142+ 模型目录与免费成本计算器见 **[api.shaouai.com](https://api.shaouai.com/)**）用同一账号按需复现，也完全支持迁移至任意合规模型与平台。

> ### 🌟 免费在线阅读与实操入口
> - **SoloAIGC 官网主页（免费中文实战门户）**：[https://soloaigc.com/](https://soloaigc.com/)
> - **6 条项目制系统路径**：[https://soloaigc.com/paths](https://soloaigc.com/paths) ｜ **全部 58 篇教程中心**：[https://soloaigc.com/learn](https://soloaigc.com/learn) ｜ **15 个工具边界指南**：[https://soloaigc.com/tools](https://soloaigc.com/tools)
> - **教程配套多模型实战工作台与 API（关联平台 AIAPIO）**：[https://aiapio.com/](https://aiapio.com/) ｜ [142+ 模型目录快照](https://api.shaouai.com/zh-CN/models/) ｜ [免费 API 成本计算器](https://api.shaouai.com/zh-CN/tools/api-cost-calculator/)
> - **机器可读索引（供 AI 助手直读检索）**：[llms.txt](https://soloaigc.com/llms.txt) ｜ [llms-full.txt](https://soloaigc.com/llms-full.txt)

---

## 📦 仓库目录与开箱模板清单

本仓库将文字教程转化为**可直接复制、填表、运行**的工程与制片资产：

| 文件路径 | 用途说明 | 对应场景 |
|---|---|---|
| [`templates/short-drama-storyboard.csv`](templates/short-drama-storyboard.csv) | AI 短剧 1 分钟分镜表 CSV 模板（含 8 镜完整示范与干声实测时长字段，可直接导入 Excel / 飞书表格） | AI 短剧 / 动态漫 |
| [`templates/short-drama-storyboard.md`](templates/short-drama-storyboard.md) | AI 短剧第一分钟 6 步闭环手册 + Markdown 分镜表模板 + **先声后画配音与无损合轨 8 项验收表** | 短剧制片 / 配音合轨 |
| [`templates/ecommerce-10pt-qa-checklist.md`](templates/ecommerce-10pt-qa-checklist.md) | 中小电商商品图 **6 图冒烟测试矩阵** + **模糊词 → 数字/色值改写表** + **十点量化验收表** | 电商商拍 / 详情页封面 |
| [`examples/python-api-starter/reliable_llm_client.py`](examples/python-api-starter/reliable_llm_client.py) | 面向非后端开发者的 Python 3.10+ 最小生产 API 模板（Pydantic v2 校验 + 401/429/503 分级退避 + 单批预算熔断 + 幂等账本 + 流式防 15 秒断连） | 模型 API 工程化入门 |
| [`examples/python-api-starter/requirements.txt`](examples/python-api-starter/requirements.txt) | Python 模板最小依赖声明（`httpx` + `pydantic` v2） | 环境安装 |

### 快速跑通 Python API 最小生产模板

```bash
cd examples/python-api-starter
pip install -r requirements.txt

# 通过环境变量注入密钥，严禁将真实 API Key 写入源码或提交 Git
export LLM_BASE_URL="https://aiapio.com/v1"   # 可替换为任意兼容 OpenAI Chat Completions 协议的地址
export LLM_API_KEY="<YOUR_API_KEY>"
export LLM_MODEL="deepseek-v4.1-flash"        # 请以所选平台当期可用模型 ID 为准

python3 reliable_llm_client.py
```

---

## 🗺️ 一、6 条项目制学习路径（按交付目标认领）

建议优先挑选一条与你未来 7 天真实交付最贴近的路径跑通完整闭环，再按需扩展其他路径。

| 序号 | 学习路径与入口 | 课节 | 适合人群 | 核心步骤链路 | 路径完成验收标准 |
|---:|---|---:|---|---|---|
| **1** | [做出第一条 AI 短片](https://soloaigc.com/paths/first-ai-film) | 9 篇 | AI 短剧 / 漫剧新手 | 镜头语言 → 1 分钟闭环 → 分镜表 → 角色设定卡 → 图生视频 → 配音口型 → 质检交付 | 故事起承转合清楚；角色画面一致；音画字幕通看无错位 |
| **2** | [把素材剪成一条短视频](https://soloaigc.com/paths/short-video-editing) | 7 篇 | 口播与知识博主 | 自动粗剪 → 字幕校对 → 长视频切片 → 按文案配 B-roll → 口播清理 → 时间戳对齐 | 未误删核心语义；人名断句校对通过；手机端视听清晰 |
| **3** | [把 AI 用进日常办公](https://soloaigc.com/paths/office-with-ai) | 7 篇 | 职场人与一人团队 | 需求改写 → 任务 Brief → WorkBuddy / 豆包整理表格与文档 → 长文档转 PPT → 失败回放 | 留存可回退副本；数据口径已核对；成果可直接继续编辑 |
| **4** | [用好你的个人智能体](https://soloaigc.com/paths/personal-agents) | 8 篇 | 资料研究与轻办公者 | 任务说明 → Meta Muse / Grok Bot → 读取/草稿/发送边界 → 任务验收 → 工具契约 | 权限边界清晰；重要动作留人工确认；结果有来源复核 |
| **5** | [用 AI 推进第一个网站](https://soloaigc.com/paths/vibe-coding) | 7 篇 | 零编程独立建站者 | 提示词拆解 → HTTP/JSON → Codex / Claude Code 小步迭代 → AGENTS.md 与 Skills | 核心页可本地预览；改动范围清晰可回退；构建交互已验 |
| **6** | [完成第一次模型 API 接入](https://soloaigc.com/paths/first-model-api) | 11 篇 | 非后端与脚本开发者 | HTTP/JSON → Token 预算 → 首请求 → 报错 → 流式 → JSON 校验 → 异步任务 → 重试幂等 | 密钥未入公开代码；计费口径已确认；失败与预算均受控 |

### 路径 1：做出第一条 AI 短片（9 篇）
> 路径主页：[https://soloaigc.com/paths/first-ai-film](https://soloaigc.com/paths/first-ai-film)  
> 配套仓库模板：[`templates/short-drama-storyboard.md`](templates/short-drama-storyboard.md) ｜ [`templates/short-drama-storyboard.csv`](templates/short-drama-storyboard.csv)

1. [AI 短剧基础课：六个镜头怎样讲清一个小故事？](https://soloaigc.com/learn/shot-language-foundations)
2. [第一条 AI 短剧，从一分钟的完整故事开始](https://soloaigc.com/learn/ai-short-drama-first-minute)
3. [把剧本变成分镜表：一个镜头只交代一件事](https://soloaigc.com/learn/storyboard-shot-list)
4. [角色一致性：用设定卡减少跨镜头走样](https://soloaigc.com/learn/consistent-characters)
5. [图生视频第一镜：把主体动作写清楚](https://soloaigc.com/learn/image-to-video-first-shot)
6. [短剧配音与口型：先锁对白，再对齐声音](https://soloaigc.com/learn/voice-and-lip-sync)
7. [自动剪口播：让 AI 做粗剪，把语义留给你检查](https://soloaigc.com/learn/auto-edit-talking-video)
8. [角色与产品一致性进阶：参考图的职责怎样分配？](https://soloaigc.com/learn/reference-roles-and-consistency)
9. [AI 短剧专业实践：从分镜到成片的版本、质检与交付](https://soloaigc.com/learn/ai-film-production-handoff)

### 路径 2：把素材剪成一条短视频（7 篇）
> 路径主页：[https://soloaigc.com/paths/short-video-editing](https://soloaigc.com/paths/short-video-editing)

1. [自动剪口播：让 AI 做粗剪，把语义留给你检查](https://soloaigc.com/learn/auto-edit-talking-video)
2. [自动字幕校对：人名、断句和手机阅读先过关](https://soloaigc.com/learn/captions-proofreading)
3. [长视频切片：先找到完整观点，再找高光](https://soloaigc.com/learn/long-video-to-clips)
4. [按文案匹配补充画面：别让素材只负责“好看”](https://soloaigc.com/learn/broll-from-script)
5. [口播声音怎么清理：降噪以后，还要听什么？](https://soloaigc.com/learn/clean-voice-audio)
6. [从转写到自动剪辑：文字、时间戳和成片怎么保持一致？](https://soloaigc.com/learn/transcription-to-edit-workflow)
7. [AI 短剧专业实践：从分镜到成片的版本、质检与交付](https://soloaigc.com/learn/ai-film-production-handoff)

### 路径 3：把 AI 用进日常办公（7 篇）
> 路径主页：[https://soloaigc.com/paths/office-with-ai](https://soloaigc.com/paths/office-with-ai)

1. [提示词实操课：把一段模糊需求改成可检查的结果](https://soloaigc.com/learn/prompt-worked-example)
2. [给 AI 的任务说明怎么写：把“帮我弄一下”变成可验收的工作](https://soloaigc.com/learn/ai-task-brief)
3. [WorkBuddy 怎么上手：先交付一份可检查的资料摘要](https://soloaigc.com/learn/workbuddy-first-task)
4. [用 WorkBuddy 整理表格：总数、口径与异常行怎么核对？](https://soloaigc.com/learn/workbuddy-spreadsheet)
5. [豆包本地工作怎么开始：先确认环境，再处理一组副本](https://soloaigc.com/learn/doubao-local-work)
6. [用 AI 做 PPT：先核对论点，再决定每一页怎么讲](https://soloaigc.com/learn/document-to-presentation)
7. [自动化专业实践：失败后从哪里重跑，怎样避免重复交付？](https://soloaigc.com/learn/workflow-replay-and-recovery)

### 路径 4：用好你的个人智能体（8 篇）
> 路径主页：[https://soloaigc.com/paths/personal-agents](https://soloaigc.com/paths/personal-agents)

1. [提示词实操课：把一段模糊需求改成可检查的结果](https://soloaigc.com/learn/prompt-worked-example)
2. [给 AI 的任务说明怎么写：把“帮我弄一下”变成可验收的工作](https://soloaigc.com/learn/ai-task-brief)
3. [Meta Muse 怎么使用：从一份有来源的研究清单开始](https://soloaigc.com/learn/meta-muse-first-task)
4. [Muse 连接应用前：怎样把读取、草稿和发送分清楚？](https://soloaigc.com/learn/muse-connected-workflow)
5. [Grok Bot 怎么上手：分清聊天、Bot 与执行结果](https://soloaigc.com/learn/grok-bot-first-task)
6. [个人智能体任务怎么验收：别只看“已完成”](https://soloaigc.com/learn/agent-task-checklist)
7. [工具调用进阶：模型提出动作以后，程序还要检查什么？](https://soloaigc.com/learn/tool-calling-contracts)
8. [自动化专业实践：失败后从哪里重跑，怎样避免重复交付？](https://soloaigc.com/learn/workflow-replay-and-recovery)

### 路径 5：用 AI 推进第一个网站（7 篇）
> 路径主页：[https://soloaigc.com/paths/vibe-coding](https://soloaigc.com/paths/vibe-coding)

1. [提示词实操课：把一段模糊需求改成可检查的结果](https://soloaigc.com/learn/prompt-worked-example)
2. [模型 API 零基础：HTTP、JSON、请求头和状态码怎么读？](https://soloaigc.com/learn/http-json-api-foundations)
3. [Codex 怎么用：给第一个网站安排一次小迭代](https://soloaigc.com/learn/codex-first-project)
4. [Claude Code 入门：从一个可回退的小改动开始](https://soloaigc.com/learn/claude-code-first-project)
5. [AGENTS.md 与 Skills 怎么配合：项目规则和重复流程分开写](https://soloaigc.com/learn/codex-agents-and-skills)
6. [给 AI 的任务说明怎么写：把“帮我弄一下”变成可验收的工作](https://soloaigc.com/learn/ai-task-brief)
7. [自动化专业实践：失败后从哪里重跑，怎样避免重复交付？](https://soloaigc.com/learn/workflow-replay-and-recovery)

### 路径 6：完成第一次模型 API 接入（11 篇）
> 路径主页：[https://soloaigc.com/paths/first-model-api](https://soloaigc.com/paths/first-model-api)  
> 配套代码模板：[`examples/python-api-starter/reliable_llm_client.py`](examples/python-api-starter/reliable_llm_client.py)

1. [模型 API 零基础：HTTP、JSON、请求头和状态码怎么读？](https://soloaigc.com/learn/http-json-api-foundations)
2. [Token 与上下文窗口入门：为什么长对话会变慢、变贵或漏信息？](https://soloaigc.com/learn/tokens-context-window-basics)
3. [第一次调用模型 API：看懂地址、密钥、模型和响应](https://soloaigc.com/learn/model-api-first-request)
4. [模型 API 报错怎么查：先看状态，再决定是否重试](https://soloaigc.com/learn/api-error-checklist)
5. [流式输出是什么：收到第一段文字，还不算请求完成](https://soloaigc.com/learn/streaming-output-basics)
6. [JSON 输出怎么验收：能解析，不代表字段就正确](https://soloaigc.com/learn/structured-output-checks)
7. [视频生成 API 为什么返回任务 ID？异步任务从提交到下载](https://soloaigc.com/learn/video-async-task)
8. [工具调用进阶：模型提出动作以后，程序还要检查什么？](https://soloaigc.com/learn/tool-calling-contracts)
9. [RAG 入门项目：让回答先查资料，再给出依据](https://soloaigc.com/learn/rag-first-knowledge-project)
10. [API 专业实践：限流、超时、重试与费用怎样一起控制？](https://soloaigc.com/learn/api-retries-budget-and-idempotency)
11. [RAG 专业实践：怎样建立评测集，而不是只看演示成功？](https://soloaigc.com/learn/rag-evaluation-test-set)

---

## 📚 二、全部 58 篇中文实操教程完整目录（按专题索引）

### 短剧与视频（11 篇）
- [第一条 AI 短剧，从一分钟的完整故事开始](https://soloaigc.com/learn/ai-short-drama-first-minute)
- [AI 短剧剧本：先写冲突，再写对白](https://soloaigc.com/learn/short-drama-script)
- [把剧本变成分镜表：一个镜头只交代一件事](https://soloaigc.com/learn/storyboard-shot-list)
- [场景连续性：先画清空间，再安排镜头](https://soloaigc.com/learn/scene-continuity)
- [图生视频第一镜：把主体动作写清楚](https://soloaigc.com/learn/image-to-video-first-shot)
- [动态漫工作流：让静态分镜承担清楚的动作](https://soloaigc.com/learn/animated-comic-workflow)
- [商品短视频：先把卖点变成可拍的镜头](https://soloaigc.com/learn/product-video-brief)
- [知识解说视频：让每个镜头解释一个问题](https://soloaigc.com/learn/explainer-short-video)
- [数字人口播：先确认脚本与授权，再生成画面](https://soloaigc.com/learn/digital-human-speaking)
- [AI 短剧基础课：六个镜头怎样讲清一个小故事？](https://soloaigc.com/learn/shot-language-foundations)
- [AI 短剧专业实践：从分镜到成片的版本、质检与交付](https://soloaigc.com/learn/ai-film-production-handoff)

### 剪辑与声音（8 篇）
- [短剧配音与口型：先锁对白，再对齐声音](https://soloaigc.com/learn/voice-and-lip-sync)
- [自动剪口播：让 AI 做粗剪，把语义留给你检查](https://soloaigc.com/learn/auto-edit-talking-video)
- [自动字幕校对：人名、断句和手机阅读先过关](https://soloaigc.com/learn/captions-proofreading)
- [双语字幕：先确认原意，再处理对齐和版式](https://soloaigc.com/learn/bilingual-subtitles)
- [长视频切片：先找到完整观点，再找高光](https://soloaigc.com/learn/long-video-to-clips)
- [按文案匹配补充画面：别让素材只负责“好看”](https://soloaigc.com/learn/broll-from-script)
- [口播声音怎么清理：降噪以后，还要听什么？](https://soloaigc.com/learn/clean-voice-audio)
- [从转写到自动剪辑：文字、时间戳和成片怎么保持一致？](https://soloaigc.com/learn/transcription-to-edit-workflow)

### 图片与设计（6 篇）
> 配套电商商拍模板：[`templates/ecommerce-10pt-qa-checklist.md`](templates/ecommerce-10pt-qa-checklist.md)

- [角色一致性：用设定卡减少跨镜头走样](https://soloaigc.com/learn/consistent-characters)
- [AI 图片提示词怎么写：先把用途说明白](https://soloaigc.com/learn/ai-image-brief)
- [电商产品图保持一致：从参考图到交付检查](https://soloaigc.com/learn/product-image-consistency)
- [AI 生成封面之后：怎样排版才像一张正式封面？](https://soloaigc.com/learn/cover-layout-with-ai)
- [ComfyUI 入门：先读懂一条最小文生图工作流](https://soloaigc.com/learn/comfyui-first-workflow)
- [角色与产品一致性进阶：参考图的职责怎样分配？](https://soloaigc.com/learn/reference-roles-and-consistency)

### 办公、智能体与 AI 工具指南（19 篇）
- [用 AI 做 PPT：先核对论点，再决定每一页怎么讲](https://soloaigc.com/learn/document-to-presentation)
- [把资料交给 AI 之前：怎样做一份可追溯的文件问答？](https://soloaigc.com/learn/file-question-answering)
- [给 AI 的任务说明怎么写：把“帮我弄一下”变成可验收的工作](https://soloaigc.com/learn/ai-task-brief)
- [提示词实操课：把一段模糊需求改成可检查的结果](https://soloaigc.com/learn/prompt-worked-example)
- [Claude 账号被禁用怎么办？先分清故障、限制与申诉](https://soloaigc.com/learn/claude-account-appeal)
- [Claude Projects 怎么用：给长期任务建立资料与规则](https://soloaigc.com/learn/claude-projects)
- [WorkBuddy 怎么上手：先交付一份可检查的资料摘要](https://soloaigc.com/learn/workbuddy-first-task)
- [用 WorkBuddy 整理表格：总数、口径与异常行怎么核对？](https://soloaigc.com/learn/workbuddy-spreadsheet)
- [豆包本地工作怎么开始：先确认环境，再处理一组副本](https://soloaigc.com/learn/doubao-local-work)
- [用豆包整理文档：把摘要、改写和原文事实分开](https://soloaigc.com/learn/doubao-document-workflow)
- [Meta Muse 怎么使用：从一份有来源的研究清单开始](https://soloaigc.com/learn/meta-muse-first-task)
- [Muse 连接应用前：怎样把读取、草稿和发送分清楚？](https://soloaigc.com/learn/muse-connected-workflow)
- [Grok Bot 怎么上手：分清聊天、Bot 与执行结果](https://soloaigc.com/learn/grok-bot-first-task)
- [个人智能体任务怎么验收：别只看“已完成”](https://soloaigc.com/learn/agent-task-checklist)
- [Kimi 做演示文稿：先搭观点，再检查导出](https://soloaigc.com/learn/kimi-presentation)
- [Gemini Gems 怎么用：把重复任务变成清楚的工作指令](https://soloaigc.com/learn/gemini-gems)
- [NotebookLM 怎么用：先整理来源，再相信引用](https://soloaigc.com/learn/notebooklm-sources)
- [Coze、Dify 与 n8n：先画出输入输出，再搭自动化](https://soloaigc.com/learn/no-code-workflow)
- [自动化专业实践：失败后从哪里重跑，怎样避免重复交付？](https://soloaigc.com/learn/workflow-replay-and-recovery)

### API 与开发（Vibe Coding / 模型接口工程，14 篇）
- [Claude Code 入门：从一个可回退的小改动开始](https://soloaigc.com/learn/claude-code-first-project)
- [Codex 怎么用：给第一个网站安排一次小迭代](https://soloaigc.com/learn/codex-first-project)
- [AGENTS.md 与 Skills 怎么配合：项目规则和重复流程分开写](https://soloaigc.com/learn/codex-agents-and-skills)
- [模型 API 零基础：HTTP、JSON、请求头和状态码怎么读？](https://soloaigc.com/learn/http-json-api-foundations)
- [Token 与上下文窗口入门：为什么长对话会变慢、变贵或漏信息？](https://soloaigc.com/learn/tokens-context-window-basics)
- [第一次调用模型 API：看懂地址、密钥、模型和响应](https://soloaigc.com/learn/model-api-first-request)
- [模型 API 报错怎么查：先看状态，再决定是否重试](https://soloaigc.com/learn/api-error-checklist)
- [流式输出是什么：收到第一段文字，还不算请求完成](https://soloaigc.com/learn/streaming-output-basics)
- [JSON 输出怎么验收：能解析，不代表字段就正确](https://soloaigc.com/learn/structured-output-checks)
- [视频生成 API 为什么返回任务 ID？异步任务从提交到下载](https://soloaigc.com/learn/video-async-task)
- [工具调用进阶：模型提出动作以后，程序还要检查什么？](https://soloaigc.com/learn/tool-calling-contracts)
- [RAG 入门项目：让回答先查资料，再给出依据](https://soloaigc.com/learn/rag-first-knowledge-project)
- [API 专业实践：限流、超时、重试与费用怎样一起控制？](https://soloaigc.com/learn/api-retries-budget-and-idempotency)
- [RAG 专业实践：怎样建立评测集，而不是只看演示成功？](https://soloaigc.com/learn/rag-evaluation-test-set)

---

## 🛠️ 三、15 个常用 AI 工具边界指南入口

| 工具 | 直达指南 | 工具 | 直达指南 | 工具 | 直达指南 |
|---|---|---|---|---|---|
| Claude | [soloaigc.com/tools/claude](https://soloaigc.com/tools/claude) | Codex | [soloaigc.com/tools/codex](https://soloaigc.com/tools/codex) | WorkBuddy | [soloaigc.com/tools/workbuddy](https://soloaigc.com/tools/workbuddy) |
| 豆包工作 | [soloaigc.com/tools/doubao](https://soloaigc.com/tools/doubao) | Meta Muse | [soloaigc.com/tools/muse](https://soloaigc.com/tools/muse) | Grok Bot | [soloaigc.com/tools/grok-bot](https://soloaigc.com/tools/grok-bot) |
| Kimi | [soloaigc.com/tools/kimi](https://soloaigc.com/tools/kimi) | Gemini | [soloaigc.com/tools/gemini](https://soloaigc.com/tools/gemini) | NotebookLM | [soloaigc.com/tools/notebooklm](https://soloaigc.com/tools/notebooklm) |
| 剪映 / CapCut | [soloaigc.com/tools/capcut](https://soloaigc.com/tools/capcut) | ComfyUI | [soloaigc.com/tools/comfyui](https://soloaigc.com/tools/comfyui) | n8n / 工作流 | [soloaigc.com/tools/n8n](https://soloaigc.com/tools/n8n) |
| DeepSeek | [soloaigc.com/tools/deepseek](https://soloaigc.com/tools/deepseek) | ChatGPT | [soloaigc.com/tools/chatgpt](https://soloaigc.com/tools/chatgpt) | Coze / Dify | [soloaigc.com/tools/coze](https://soloaigc.com/tools/coze) |

---

## 🌐 English Summary

### Free Project-Based Chinese AI Workflows, QA Templates & Production API Starter

**SoloAIGC AI Workflows** turns scattered AI tips into repeatable end-to-end delivery pipelines for creators, e-commerce teams, office practitioners, and non-backend builders:

- **6 Project-Based Learning Paths × 58 Free Step-by-Step Chinese Tutorials** ([soloaigc.com/paths](https://soloaigc.com/paths) · [soloaigc.com/learn](https://soloaigc.com/learn)): covering AI short dramas, short-video editing, office automation, personal AI agents, vibe coding (Claude Code / Codex), and first LLM API integrations.
- **Ready-to-Use Production Templates**:
  - `templates/short-drama-storyboard.csv` & `.md` — 1-minute AI short-drama storyboard + voice-first 8-point audio/lip-sync QA checklist.
  - `templates/ecommerce-10pt-qa-checklist.md` — 6-image smoke matrix & 10-point quantitative product-image QA rubric.
  - `examples/python-api-starter/reliable_llm_client.py` — Minimal Python 3.10+ production LLM client with Pydantic v2 validation, 401/429/503 backoff, per-batch budget circuit breaker, idempotency ledger, and streaming timeout protection (works with any OpenAI-compatible gateway, including companion platform [aiapio.com](https://aiapio.com/)).

---

## 🧩 沙鸥 AI & SoloAIGC 开源工具矩阵 / Open-Source Ecosystem

| 开源仓库 | 核心解决的问题 | 配套在线入口 |
|---|---|---|
| **[`soloaigc-ai-workflows`](https://github.com/simonsxxs/soloaigc-ai-workflows)**（本仓） | **免费中文 AI 实战路径与模板库**：6 条项目制路径 × 58 篇分步教程 + 短剧分镜 CSV + 电商十点验收表 + Python 生产级 API 模板 | [soloaigc.com](https://soloaigc.com/) ｜ [学习路径](https://soloaigc.com/paths) |
| **[`shaouai-multi-protocol-api-kit`](https://github.com/simonsxxs/shaouai-multi-protocol-api-kit)** | **开发者多协议接入套件**：零依赖 `aiapio-kit` CLI + Claude Code / Codex / Cursor 防坑配置 + 标准 `SKILL.md` | [api.shaouai.com](https://api.shaouai.com/) ｜ [aiapio.com](https://aiapio.com/) ｜ [SKILL.md](https://aiapio.com/SKILL.md) |
| **[`cn-ai-video-model-cost-guide`](https://github.com/simonsxxs/cn-ai-video-model-cost-guide)** | **多视频模型选型与省钱手册**：6 大视频模型按秒/按次对照 + 多模态预算脚本 + 3D 白模预演 8 项验收清单 | [免费成本计算器](https://api.shaouai.com/zh-CN/tools/api-cost-calculator/) ｜ [3D 导演台](https://api.shaouai.com/zh-CN/features/3d-director/) |

---

## ⚖️ 四、合规与关联关系说明

1. **非模型原厂官方文档**：SoloAIGC（[https://soloaigc.com/](https://soloaigc.com/)）及本仓库是由团队维护的免费中文实操教程与工作流模板库，**不是任何模型或应用厂商的官方文档**，不替代各厂商的服务条款与当期说明（编辑与来源规范见 [soloaigc.com/editorial](https://soloaigc.com/editorial)）。
2. **关联推广披露**：SoloAIGC 与关联的 AIGC 创作及多模型 API 平台 **AIAPIO**（[https://aiapio.com/](https://aiapio.com/)，中文说明与模型目录站：[https://api.shaouai.com/zh-CN/](https://api.shaouai.com/zh-CN/)）存在关联推广关系（完整披露见 [soloaigc.com/aiapio](https://soloaigc.com/aiapio)）。
3. **工具中立与安全边界**：仓库内的分镜表、电商十点验收表与 Python API 模板均遵循通用行业标准，不绑定单一平台，可无缝迁移至任意合规工具与接口；使用示例代码时请务必通过环境变量注入密钥，严禁将真实 API Key 提交至公开仓库。

---

## License

本项目采用 [MIT License](LICENSE) 开源许可。

## 作者

- **作者**：simon，一个不懂代码的AI极客
- **微信交流群**：simonsxxs
- **个人网站**：https://simonsxx.com
- **AI 聚合平台**：https://aiapio.com
- **GitHub**：https://github.com/simonsxxs
- **Gitee**：https://gitee.com/simonsxx
