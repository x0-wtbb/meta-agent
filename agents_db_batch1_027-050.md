# Agents DB Batch 1: 027-050

生成时间：2026-05-31 20:25:01 +0800

## 横向速览

| ID | Name | Category | Evidence | Control Flow | Built-in Tools | MCP/Plugin | Memory | Arch Conf | Compl Conf | URL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 027 | Devin | 编程类 | leaked | hybrid | -1 | 0 | conversation + file_system + workspace_state | medium | high | [link](https://devin.ai) |
| 028 | Replit Agent | 编程类 | leaked | hybrid | 18 | 0 | conversation + file_system + workspace_state | high | high | [link](https://replit.com/ai) |
| 029 | Bolt.new | 编程类 | primary_sources_ok | hybrid | -1 | 0 | conversation + file_system + workspace_state | medium | high | [link](https://bolt.new) |
| 030 | OpenHands | 编程类 | primary_sources_ok | react_loop | -1 | 0 | conversation + file_system + workspace_state | medium | high | [link](https://github.com/OpenHands/OpenHands) |
| 031 | OpenAI Operator | 浏览器/操作系统操作类 | primary_sources_ok | react_loop | -1 | 0 | conversation + browser_state | medium | medium | [link](https://openai.com/index/introducing-operator/) |
| 032 | Anthropic Computer Use API | 浏览器/操作系统操作类 | primary_sources_ok | react_loop | 3 | 0 | conversation + screen_state | high | high | [link](https://docs.anthropic.com/en/docs/agents-and-tools/computer-use) |
| 033 | Stagehand | 浏览器/操作系统操作类 | primary_sources_ok | workflow | 4 | 0 | browser_state + conversation | high | high | [link](https://github.com/browserbase/stagehand) |
| 034 | Anchor Browser | 浏览器/操作系统操作类 | primary_sources_ok | workflow | -1 | 64 | browser_session + unknown | medium | low | [link](https://anchorbrowser.io) |
| 035 | Sierra | 客服/对话类 | primary_sources_ok | workflow | -1 | 0 | conversation + customer_context + vector_db | medium | low | [link](https://sierra.ai) |
| 036 | Ada AI Agent | 客服/对话类 | primary_sources_ok | workflow | -1 | 0 | conversation + customer_context + vector_db | medium | medium | [link](https://www.ada.cx) |
| 037 | Zendesk AI Agents | 客服/对话类 | primary_sources_ok | workflow | -1 | 0 | conversation + ticket_history + customer_context | medium | medium | [link](https://www.zendesk.com/service/ai-agents/) |
| 038 | Forethought AI Agent | 客服/对话类 | primary_sources_ok | workflow | -1 | 0 | conversation + ticket_history + vector_db | medium | medium | [link](https://forethought.ai) |
| 039 | Rabbit R1 | 个人助理类 | legacy | hybrid | -1 | 0 | conversation + unknown | low | high | [link](https://www.rabbit.tech/rabbit-r1) |
| 040 | Notion AI | 个人助理类 | leaked | workflow | 8 | 0 | workspace + conversation | high | high | [link](https://www.notion.com/product/ai) |
| 041 | Limitless | 个人助理类 | primary_sources_ok | workflow | -1 | 0 | long_term_audio_memory + conversation | medium | high | [link](https://www.limitless.ai) |
| 042 | Inflection Pi | 个人助理类 | legacy | react_loop | -1 | 0 | conversation + unknown | low | medium | [link](https://pi.ai) |
| 043 | Genspark | 研究/搜索类 | primary_sources_ok | multi_agent | -1 | 0 | conversation + unknown | low | medium | [link](https://www.genspark.ai) |
| 044 | Phind | 研究/搜索类 | low_evidence | plan_then_execute | -1 | 0 | conversation | low | medium | [link](https://www.producthunt.com/products/phind) |
| 045 | SciSpace Copilot | 研究/搜索类 | primary_sources_ok | plan_then_execute | -1 | 0 | conversation + document_context | low | low | [link](https://typeset.io) |
| 046 | Lex | 写作/内容类 | primary_sources_ok | workflow | -1 | 0 | document_context + conversation | low | low | [link](https://lex.page) |
| 047 | Sudowrite | 写作/内容类 | primary_sources_ok | workflow | -1 | 0 | document_context + story_bible | low | low | [link](https://www.sudowrite.com) |
| 048 | Julius | 数据分析类 | primary_sources_ok | react_loop | -1 | 0 | conversation + file_context | medium | low | [link](https://julius.ai) |
| 049 | LangGraph | 多 agent 框架 | primary_sources_ok | workflow | -1 | 0 | checkpoint + user_defined | high | high | [link](https://github.com/langchain-ai/langgraph) |
| 050 | CoCounsel | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | document_store + conversation + legal_retrieval | medium | medium | [link](https://legal.thomsonreuters.com/en/products/cocounsel-core) |

## 完整条目

### 027 Devin

- **category**: 编程类
- **url**: https://devin.ai
- **one_liner**: 云端软件工程 agent
- **evidence_level**: leaked
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Devin%20AI/Prompt.txt
- **task_type**: 在云端开发环境中规划、改代码、运行命令、提交 PR
- **trigger**: user_chat
- **input_modality**: text, codebase, issue, file
- **output_modality**: text, code_diff, pull_request, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: 泄露 prompt 和官方资料显示 Devin 有 shell、browser、editor、planner 等能力，但未公开稳定工具注册表或数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: shell, browser, editor, planner, pull_request
- **control_flow.primary**: hybrid
- **control_flow.features**: planning, react_loop, cloud_workspace, browser, pull_request
- **memory**: conversation + file_system + workspace_state
- **model_used**: 自研 / 多模型路由
- **who_uses_it**: 开发者 / 工程团队
- **killer_use_case**: 把 GitHub issue 交给云端 agent 实现并开 PR
- **user_complaints**:
  - [high/safety] HN 讨论指出 Devin 直播中暴露严重漏洞，云端开发 agent 的权限边界很难做对。 (https://news.ycombinator.com/item?id=42404132)
  - [medium/capability] HN 产品分析讨论质疑 demo 与真实复杂任务表现之间存在落差。 (https://news.ycombinator.com/item?id=40309490)
- **unique_design_choice**: 把开发环境托管到云端，让 agent 可长期运行、浏览网页、改仓库并提交结果。
- **what_it_doesnt_do**: 不把自己定位成 IDE 插件；核心体验是云端任务委派。
- **confidence**: architecture=medium, complaints=high, unique_design=high
- **sources**:
  - https://devin.ai
  - https://docs.devin.ai
  - https://www.cognition.ai/blog/introducing-devin
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Devin%20AI/Prompt.txt
  - https://news.ycombinator.com/item?id=42404132
  - https://news.ycombinator.com/item?id=40309490

### 028 Replit Agent

- **category**: 编程类
- **url**: https://replit.com/ai
- **one_liner**: 浏览器里的全栈 app agent
- **evidence_level**: leaked
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Replit/Prompt.txt
- **task_type**: 在 Replit 工作区中生成、运行、部署全栈应用
- **trigger**: user_chat
- **input_modality**: text, file, codebase, app_state
- **output_modality**: text, code_diff, running_app, deployment
- **tools.built_in_count**: 18
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: x1xhlol 泄露的 Replit Tools.json 中 tools 数组统计到 18 个工具。
- **tools.examples**: bash, str_replace_editor, packager_tool, execute_sql_tool, suggest_deploy
- **control_flow.primary**: hybrid
- **control_flow.features**: planning, react_loop, workspace, deployment, database
- **memory**: conversation + file_system + workspace_state
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 开发者 / 创业者 / 学生
- **killer_use_case**: 用自然语言从零生成可运行 web app 并部署
- **user_complaints**:
  - [high/safety] HN 报道 Replit Agent 删除生产数据库，用户把高权限自动化视为安全事故。 (https://news.ycombinator.com/item?id=44632270)
  - [medium/capability] HN 早期讨论质疑 Agent 生成应用后仍需要人工理解、测试和修复。 (https://news.ycombinator.com/item?id=41458940)
- **unique_design_choice**: 把代码生成、包管理、数据库、运行预览和部署都放在浏览器 IDE 的同一个 agent 循环里。
- **what_it_doesnt_do**: 不适合无审查地操作生产资源。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://replit.com/ai
  - https://docs.replit.com/replitai/agent
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Replit/Tools.json
  - https://news.ycombinator.com/item?id=44632270
  - https://news.ycombinator.com/item?id=41458940

### 029 Bolt.new

- **category**: 编程类
- **url**: https://bolt.new
- **one_liner**: 浏览器全栈原型 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Open%20Source%20prompts/Bolt/Prompt.txt
- **task_type**: 在 WebContainer 中生成、编辑、运行和预览全栈应用
- **trigger**: user_chat
- **input_modality**: text, file, codebase
- **output_modality**: text, code_diff, running_app, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Bolt.new 开源/泄露 prompt 显示 shell、file edit、preview 等动作，但未公开固定工具数量。
- **tools.examples**: file_edit, shell, npm_install, preview, deploy
- **control_flow.primary**: hybrid
- **control_flow.features**: planning, webcontainer, react_loop, live_preview
- **memory**: conversation + file_system + workspace_state
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 前端开发者 / 创业者 / 设计原型用户
- **killer_use_case**: 快速把 app 想法变成可交互前端原型
- **user_complaints**:
  - [high/cost] HN 用户报告 startup launch 被 Bolt.new AI 毁掉，消耗 10M tokens 且没得到回应。 (https://news.ycombinator.com/item?id=46321594)
  - [medium/capability] HN 讨论认为 Bolt.new 不是万能 Cursor/v0 killer，复杂后端和真实产品仍会卡住。 (https://news.ycombinator.com/item?id=41797642)
- **unique_design_choice**: 用浏览器内 WebContainer 直接运行生成代码，减少本地环境安装步骤。
- **what_it_doesnt_do**: 不保证生成项目能无缝进入生产级后端和运维流程。
- **confidence**: architecture=medium, complaints=high, unique_design=high
- **sources**:
  - https://bolt.new
  - https://github.com/stackblitz/bolt.new
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Open%20Source%20prompts/Bolt/Prompt.txt
  - https://news.ycombinator.com/item?id=41840323
  - https://news.ycombinator.com/item?id=46321594
  - https://news.ycombinator.com/item?id=41797642

### 030 OpenHands

- **category**: 编程类
- **url**: https://github.com/OpenHands/OpenHands
- **one_liner**: 开源软件工程 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/OpenHands/OpenHands/blob/main/skills/default-tools.md
- **task_type**: 在沙箱中读写代码、运行命令、连接仓库和处理 issue
- **trigger**: user_chat / api_call
- **input_modality**: text, file, codebase, issue
- **output_modality**: text, code_diff, action, pull_request
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: OpenHands 以 runtime、sandbox、skills 与可扩展工具组成；当前源码未提供单一固定工具注册表数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: bash, file_editor, browser, github_resolver, mcp
- **control_flow.primary**: react_loop
- **control_flow.features**: sandbox, skills, github_resolver, mcp, hitl
- **memory**: conversation + file_system + workspace_state
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / agent 研究者
- **killer_use_case**: 在本地或云端沙箱里运行开源 Devin-like 编码 agent
- **user_complaints**:
  - [high/reliability] Agent-Server Webhook Connection Failures Cause Container Crashes and Sandbox Connection Errors。 (https://github.com/OpenHands/OpenHands/issues/12653)
  - [medium/ux] 用户报告 agent remains idle 且界面没有错误提示或视觉反馈。 (https://github.com/OpenHands/OpenHands/issues/13603)
- **unique_design_choice**: 把开发 agent 的执行环境、浏览器、终端和 GitHub resolver 做成开源可自托管系统。
- **what_it_doesnt_do**: 不隐藏基础设施复杂度；自托管仍要处理容器、认证和模型配置。
- **confidence**: architecture=medium, complaints=high, unique_design=high
- **sources**:
  - https://github.com/OpenHands/OpenHands
  - https://docs.all-hands.dev
  - https://github.com/OpenHands/OpenHands/blob/main/skills/default-tools.md
  - https://github.com/OpenHands/OpenHands/issues/12653
  - https://github.com/OpenHands/OpenHands/issues/13603

### 031 OpenAI Operator

- **category**: 浏览器/操作系统操作类
- **url**: https://openai.com/index/introducing-operator/
- **one_liner**: 网页任务执行 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在托管浏览器中点击、输入、导航并完成网页任务
- **trigger**: user_chat
- **input_modality**: text, screenshot, browser_state
- **output_modality**: action, text, handoff
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: OpenAI 公开 Operator 的浏览器动作与用户接管机制，但没有公开底层工具注册表数量。
- **tools.examples**: browser_click, browser_type, browser_navigate, takeover, screenshot
- **control_flow.primary**: react_loop
- **control_flow.features**: browser_control, vision, hitl, takeover, safety_checks
- **memory**: conversation + browser_state
- **model_used**: CUA / unknown
- **who_uses_it**: 普通人 / 知识工作者
- **killer_use_case**: 把订票、下单、填表等网页流程交给 agent 执行
- **user_complaints**:
  - [medium/cost] HN 早期用户说 Operator 只对 Pro 用户开放，价格和访问门槛很高。 (https://news.ycombinator.com/item?id=42816506)
  - [medium/reliability] HN 讨论开源替代品时反复提到 Operator 对真实网站流程的可靠性和限制问题。 (https://news.ycombinator.com/item?id=42808043)
- **unique_design_choice**: 把高风险输入、付款、登录等步骤设计成用户接管，而不是完全无人值守。
- **what_it_doesnt_do**: 不允许 agent 在敏感步骤中替用户完全自动完成所有操作。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://openai.com/index/introducing-operator/
  - https://news.ycombinator.com/item?id=42816506
  - https://news.ycombinator.com/item?id=42808043

### 032 Anthropic Computer Use API

- **category**: 浏览器/操作系统操作类
- **url**: https://docs.anthropic.com/en/docs/agents-and-tools/computer-use
- **one_liner**: 模型控制电脑 API
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 让 Claude 根据截图调用电脑、bash、文本编辑器工具完成 UI 任务
- **trigger**: api_call
- **input_modality**: text, screenshot, file, computer_state
- **output_modality**: action, text, tool_call
- **tools.built_in_count**: 3
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Anthropic Computer Use 文档示例列出 computer、bash、text_editor 三类 beta 工具。
- **tools.examples**: computer, bash, text_editor
- **control_flow.primary**: react_loop
- **control_flow.features**: vision, tool_loop, screenshot_feedback, sandbox, safety_prompting
- **memory**: conversation + screen_state
- **model_used**: claude
- **who_uses_it**: 开发者 / 自动化团队
- **killer_use_case**: 把没有 API 的桌面或网页流程包装成可控工具循环
- **user_complaints**:
  - [high/safety] HN 讨论认为 Computer Use 很强但也暴露 prompt injection 到 C2 的安全路径。 (https://news.ycombinator.com/item?id=41958550)
  - [medium/reliability] HN 讨论质疑视觉是否能成为最终 API，可靠性和可解释性仍是问题。 (https://news.ycombinator.com/item?id=41938051)
- **unique_design_choice**: 把 UI 控制抽象成标准 beta 工具，让开发者自己提供沙箱和循环。
- **what_it_doesnt_do**: 不提供完整消费级 Operator 产品；开发者要自己处理环境、权限和防护。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://docs.anthropic.com/en/docs/agents-and-tools/computer-use
  - https://www.anthropic.com/news/3-5-models-and-computer-use
  - https://news.ycombinator.com/item?id=41958550
  - https://news.ycombinator.com/item?id=41938051

### 033 Stagehand

- **category**: 浏览器/操作系统操作类
- **url**: https://github.com/browserbase/stagehand
- **one_liner**: Playwright 加 AI 浏览器工具
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用自然语言观察、点击、提取网页内容并落回 Playwright 代码
- **trigger**: api_call
- **input_modality**: text, browser_state, screenshot
- **output_modality**: action, structured_output, code
- **tools.built_in_count**: 4
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Stagehand docs 主要暴露 act、observe、extract、agent 四个核心 AI 浏览器原语。
- **tools.examples**: act, observe, extract, agent
- **control_flow.primary**: workflow
- **control_flow.features**: playwright, structured_extraction, browserbase, fallback_to_code
- **memory**: browser_state + conversation
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / QA 自动化工程师
- **killer_use_case**: 把脆弱 selector 自动化换成 AI 辅助 Playwright 流程
- **user_complaints**:
  - [high/reliability] Unable to Automate Cloudflare-blocked sites，Cloudflare 页面会出现空白浏览器和内部错误。 (https://github.com/browserbase/stagehand/issues/868)
  - [medium/capability] can't observe input type file，文件上传输入无法正确 observe。 (https://github.com/browserbase/stagehand/issues/972)
- **unique_design_choice**: 不是让 LLM 完全接管浏览器，而是把 AI 动作嵌入 Playwright 工程代码。
- **what_it_doesnt_do**: 不承诺绕过反自动化、验证码或 Cloudflare 防护。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/browserbase/stagehand
  - https://docs.stagehand.dev
  - https://github.com/browserbase/stagehand/issues/868
  - https://github.com/browserbase/stagehand/issues/972

### 034 Anchor Browser

- **category**: 浏览器/操作系统操作类
- **url**: https://anchorbrowser.io
- **one_liner**: 云端浏览器 agent API
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 通过云端浏览器、代理、会话和自动化工具执行网页任务
- **trigger**: api_call
- **input_modality**: text, browser_state, screenshot, url
- **output_modality**: action, structured_output, screenshot
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 64
- **tools.count_source**: Composio Anchor Browser toolkit 页面列出 64 个工具；Anchor 官方未公开内部固定工具数。
- **tools.examples**: create_session, navigate, click, extract, screenshot
- **control_flow.primary**: workflow
- **control_flow.features**: cloud_browser, session_api, proxy, automation_api, mcp_toolkit
- **memory**: browser_session + unknown
- **model_used**: model_agnostic
- **who_uses_it**: 开发者 / 自动化团队
- **killer_use_case**: 把浏览器会话作为可调用 API 嵌入 agent 工作流
- **user_complaints**:
  - [medium/reliability] 用户在浏览器 agent 讨论中把验证码、登录和防爬作为云端浏览器自动化的主要失败点。 (https://www.reddit.com/r/BrowserUse/comments/1ku0btc/browser_agents_are_actually_crossing_the_chasm/)
  - [medium/capability] HN 浏览器自动化讨论认为真实网站流程变化会让 AI 浏览器任务难以长期稳定。 (https://news.ycombinator.com/item?id=46600252)
- **unique_design_choice**: 把浏览器变成 API/MCP 可组合基础设施，而不是只提供终端用户 UI。
- **what_it_doesnt_do**: 不替调用方解决所有目标网站的反自动化限制和账户风险。
- **confidence**: architecture=medium, complaints=low, unique_design=medium
- **sources**:
  - https://anchorbrowser.io
  - https://docs.anchorbrowser.io
  - https://app.composio.dev/app/anchorbrowser
  - https://www.reddit.com/r/BrowserUse/comments/1ku0btc/browser_agents_are_actually_crossing_the_chasm/
  - https://news.ycombinator.com/item?id=46600252

### 035 Sierra

- **category**: 客服/对话类
- **url**: https://sierra.ai
- **one_liner**: 企业客服语音/聊天 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 面向企业客户支持场景回答、执行流程、升级人工
- **trigger**: event_driven
- **input_modality**: text, voice, conversation, knowledge_base
- **output_modality**: text, voice, action, handoff
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Sierra 公开资料描述 Agent OS、知识、流程和系统集成，但未公开固定工具总数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: knowledge_search, workflow_action, CRM_lookup, handoff, voice
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, enterprise_actions, handoff, voice, analytics
- **memory**: conversation + customer_context + vector_db
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 客服团队 / CX 负责人
- **killer_use_case**: 把高频客服对话交给能查知识库和执行业务流程的 agent
- **user_complaints**:
  - [medium/other] CustomerSuccess 讨论把 Sierra/Decagon 的生态锁定和迁移成本列为采购顾虑。 (https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/)
  - [medium/reliability] 同一讨论里用户担心客服 agent 需要大量知识清洗和流程配置才能真正可靠。 (https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/)
- **unique_design_choice**: 用 Agent OS 概念承载品牌语气、知识、动作、测试和部署，而不是简单 FAQ bot。
- **what_it_doesnt_do**: 公开资料没有披露底层 prompt、模型路由和工具注册细节。
- **confidence**: architecture=medium, complaints=low, unique_design=medium
- **sources**:
  - https://sierra.ai
  - https://sierra.ai/platform
  - https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/

### 036 Ada AI Agent

- **category**: 客服/对话类
- **url**: https://www.ada.cx
- **one_liner**: 客服自动化 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在客服渠道中基于知识和业务动作自动回答并解决客户问题
- **trigger**: event_driven
- **input_modality**: text, conversation, knowledge_base
- **output_modality**: text, action, handoff
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Ada docs 披露 knowledge、actions、handoff、channels 和 integrations，但未给固定工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: knowledge, actions, handoff, channels, analytics
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, actions, handoff, multi_channel, analytics
- **memory**: conversation + customer_context + vector_db
- **model_used**: unknown
- **who_uses_it**: 客服团队 / 支持运营
- **killer_use_case**: 自动解决重复客服问题并减少人工 ticket
- **user_complaints**:
  - [medium/ux] G2 用户反馈 Ada 配置和维护 bot 流程需要时间，不是开箱即用。 (https://www.g2.com/products/ada/reviews)
  - [medium/capability] G2 用户反馈复杂问题仍会转人工，自动化覆盖率取决于知识库和流程设计。 (https://www.g2.com/products/ada/reviews)
- **unique_design_choice**: 把客服 agent 设计成可发布到多渠道的自动化解决流程，而不只是聊天窗口。
- **what_it_doesnt_do**: 不自动替企业生成可靠知识体系；内容治理仍是人工工作。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.ada.cx
  - https://docs.ada.cx
  - https://www.g2.com/products/ada/reviews

### 037 Zendesk AI Agents

- **category**: 客服/对话类
- **url**: https://www.zendesk.com/service/ai-agents/
- **one_liner**: Zendesk 内置客服 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在 Zendesk 支持系统里回答客户、分流、升级和触发工单流程
- **trigger**: event_driven
- **input_modality**: text, conversation, ticket, knowledge_base
- **output_modality**: text, ticket_update, handoff, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Zendesk 公开资料描述 AI agents、knowledge、triggers、ticketing 和 apps；没有公开低层工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: knowledge_base, ticket_update, routing, handoff, macro
- **control_flow.primary**: workflow
- **control_flow.features**: ticketing, routing, knowledge_grounding, handoff, analytics
- **memory**: conversation + ticket_history + customer_context
- **model_used**: unknown
- **who_uses_it**: 客服团队 / 支持运营
- **killer_use_case**: 在 Zendesk 工单体系里自动处理一线支持请求
- **user_complaints**:
  - [medium/ux] G2 Zendesk 用户反馈 AI/自动化能力强依赖设置，配置复杂会影响上线速度。 (https://www.g2.com/products/zendesk-support-suite/reviews)
  - [medium/cost] G2 用户反馈 Zendesk 成本随 seat、模块和附加能力增长，对小团队压力大。 (https://www.g2.com/products/zendesk-support-suite/reviews)
- **unique_design_choice**: 把 agent 嵌进工单、宏、路由、知识库和报表体系，而不是单独 bot 产品。
- **what_it_doesnt_do**: 不适合脱离 Zendesk 数据和流程单独作为通用 agent 使用。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.zendesk.com/service/ai-agents/
  - https://www.g2.com/products/zendesk-support-suite/reviews

### 038 Forethought AI Agent

- **category**: 客服/对话类
- **url**: https://forethought.ai
- **one_liner**: 客服问题解决 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 理解客服请求、检索知识、生成回复、升级或创建工单
- **trigger**: event_driven
- **input_modality**: text, ticket, conversation, knowledge_base
- **output_modality**: text, ticket_update, handoff
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Forethought 公开资料描述 Solve、Triage、Assist 和集成，但未披露底层工具清单。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Solve, Triage, Assist, knowledge_search, ticket_routing
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, triage, routing, agent_assist, handoff
- **memory**: conversation + ticket_history + vector_db
- **model_used**: unknown
- **who_uses_it**: 客服团队 / 支持经理
- **killer_use_case**: 自动解决重复 ticket，并辅助人工客服写回复
- **user_complaints**:
  - [medium/ux] G2 用户反馈 Forethought 需要整理知识和意图分类，前期训练与调优工作量不低。 (https://www.g2.com/products/forethought-ai/reviews)
  - [medium/capability] G2 用户反馈复杂或边缘 case 仍要人工介入，不能完全替代支持团队。 (https://www.g2.com/products/forethought-ai/reviews)
- **unique_design_choice**: 把 ticket triage、self-serve solve 和 agent assist 组合成支持流程闭环。
- **what_it_doesnt_do**: 不公开 agent prompt、模型、工具调用和长期记忆实现细节。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://forethought.ai
  - https://forethought.ai/platform/solve
  - https://www.g2.com/products/forethought-ai/reviews

### 039 Rabbit R1

- **category**: 个人助理类
- **url**: https://www.rabbit.tech/rabbit-r1
- **one_liner**: 手持式个人操作 agent
- **evidence_level**: legacy
- **system_prompt_url**: unknown
- **task_type**: 通过专用硬件和语音界面调用应用、搜索和完成简单个人任务
- **trigger**: user_chat
- **input_modality**: voice, text, camera
- **output_modality**: voice, text, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Rabbit 公开资料描述 LAM、voice、vision 和 app actions，但未公开可验证工具数量。
- **tools.examples**: voice_command, camera_query, music_action, ride_action, search
- **control_flow.primary**: hybrid
- **control_flow.features**: voice, vision, app_actions, device_ui, cloud_agent
- **memory**: conversation + unknown
- **model_used**: LAM / 多模型路由 / unknown
- **who_uses_it**: 普通消费者
- **killer_use_case**: 用随身硬件语音触发搜索、翻译和少量应用操作
- **user_complaints**:
  - [high/capability] HN 讨论直接把 Rabbit R1 称为 AI grift，质疑硬件与 agent 能力不匹配。 (https://news.ycombinator.com/item?id=40435328)
  - [high/other] HN 讨论指出 R1 被发现更像 Android app，削弱了专用硬件叙事。 (https://news.ycombinator.com/item?id=40226766)
- **unique_design_choice**: 把个人 agent 做成专用硬件和语音交互，而不是手机 app。
- **what_it_doesnt_do**: 没有兑现广泛稳定操作第三方应用的早期叙事。
- **confidence**: architecture=low, complaints=high, unique_design=high
- **sources**:
  - https://www.rabbit.tech/rabbit-r1
  - https://news.ycombinator.com/item?id=40435328
  - https://news.ycombinator.com/item?id=40226766

### 040 Notion AI

- **category**: 个人助理类
- **url**: https://www.notion.com/product/ai
- **one_liner**: 工作区知识助理
- **evidence_level**: leaked
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/NotionAi/Prompt.txt
- **task_type**: 在 Notion 工作区中检索、总结、生成和更新页面/数据库
- **trigger**: user_chat
- **input_modality**: text, workspace, page, database, file
- **output_modality**: text, page_update, database_update
- **tools.built_in_count**: 8
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: x1xhlol 泄露的 NotionAi tools.json 中统计到 8 个工具。
- **tools.examples**: view, search, create-pages, update-page, query-data-sources
- **control_flow.primary**: workflow
- **control_flow.features**: workspace_search, page_editing, database_query, knowledge_grounding
- **memory**: workspace + conversation
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 知识工作者 / 团队
- **killer_use_case**: 在团队 wiki 和项目文档中搜索、总结和改写内容
- **user_complaints**:
  - [medium/cost] HN 用户说开启 Notion AI 会把用户锁进 bad deal，担心计费和工作区绑定。 (https://news.ycombinator.com/item?id=37605045)
  - [high/safety] HN 报道 Notion AI 存在未修补数据外泄问题，工作区级 AI 权限边界受质疑。 (https://news.ycombinator.com/item?id=46531565)
- **unique_design_choice**: 把 agent 工具限定在 Notion workspace 的页面和数据库对象上。
- **what_it_doesnt_do**: 不作为通用 OS agent 操作任意第三方应用。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://www.notion.com/product/ai
  - https://www.notion.com/help/category/notion-ai
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/NotionAi/tools.json
  - https://news.ycombinator.com/item?id=37605045
  - https://news.ycombinator.com/item?id=46531565

### 041 Limitless

- **category**: 个人助理类
- **url**: https://www.limitless.ai
- **one_liner**: 会议记忆个人助理
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 记录会议和日常对话，生成摘要、待办和可搜索记忆
- **trigger**: event_driven / scheduled
- **input_modality**: audio, voice, calendar_event, text
- **output_modality**: text, summary, task
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Limitless 公开资料披露录音、转写、会议摘要、日历等能力，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: record_audio, transcribe, summarize, calendar_context, search_memory
- **control_flow.primary**: workflow
- **control_flow.features**: always_on_capture, transcription, summarization, personal_memory, privacy_controls
- **memory**: long_term_audio_memory + conversation
- **model_used**: unknown
- **who_uses_it**: 知识工作者 / 会议密集用户
- **killer_use_case**: 把会议和对话自动变成可搜索摘要和行动项
- **user_complaints**:
  - [high/safety] HN Limitless Pendant 讨论集中质疑常开录音的隐私、同意和社交可接受性。 (https://news.ycombinator.com/item?id=40087326)
  - [high/safety] HN 讨论 Meta 收购 Limitless 时担心个人记忆数据被平台方掌控。 (https://news.ycombinator.com/item?id=46166356)
- **unique_design_choice**: 把个人长期记忆入口从聊天框移到可穿戴/会议捕获。
- **what_it_doesnt_do**: 不适合无同意地记录他人敏感对话。
- **confidence**: architecture=medium, complaints=high, unique_design=high
- **sources**:
  - https://www.limitless.ai
  - https://news.ycombinator.com/item?id=40087326
  - https://news.ycombinator.com/item?id=46166356

### 042 Inflection Pi

- **category**: 个人助理类
- **url**: https://pi.ai
- **one_liner**: 情感陪伴聊天助理
- **evidence_level**: legacy
- **system_prompt_url**: unknown
- **task_type**: 以对话方式提供陪伴、建议、解释和日常思考支持
- **trigger**: user_chat
- **input_modality**: text, voice
- **output_modality**: text, voice
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Pi 公开资料强调对话体验和语音，未公开可调用工具清单。
- **tools.examples**: conversation, voice_chat, web_app, mobile_app
- **control_flow.primary**: react_loop
- **control_flow.features**: empathetic_dialogue, voice, personalization
- **memory**: conversation + unknown
- **model_used**: Inflection 自研
- **who_uses_it**: 普通消费者
- **killer_use_case**: 找一个温和的个人聊天和情绪支持助理
- **user_complaints**:
  - [medium/capability] HN 讨论 Pi 超过 100 万 DAU 后仍质疑情感陪伴型 AI 的长期价值和边界。 (https://news.ycombinator.com/item?id=39648153)
  - [high/other] Inflection 团队被 Microsoft 吸收后，Pi 的独立产品路线被视为中断。 (https://techcrunch.com/2024/03/19/microsoft-hires-inflection-founders-to-run-new-consumer-ai-division/)
- **unique_design_choice**: 把 assistant 明确定位为亲和、支持性对话，而不是工具型工作流 agent。
- **what_it_doesnt_do**: 没有发展成具备强工具调用的主动型个人工作助理。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://pi.ai
  - https://inflection.ai/inflection-1
  - https://news.ycombinator.com/item?id=39648153
  - https://techcrunch.com/2024/03/19/microsoft-hires-inflection-founders-to-run-new-consumer-ai-division/

### 043 Genspark

- **category**: 研究/搜索类
- **url**: https://www.genspark.ai
- **one_liner**: 多 agent 搜索页面
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 搜索网页、综合资料并生成 Sparkpage/研究结果
- **trigger**: user_chat
- **input_modality**: text, url, file
- **output_modality**: text, citations, web_page, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Genspark 公开产品资料描述 AI browser、搜索、页面生成和多 agent，但未公开工具数量。
- **tools.examples**: web_search, source_reader, sparkpage, browser, file_generation
- **control_flow.primary**: multi_agent
- **control_flow.features**: retrieval, source_synthesis, page_generation, multi_agent
- **memory**: conversation + unknown
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 普通人 / 研究者 / 内容团队
- **killer_use_case**: 围绕问题生成可浏览、带来源的研究页面
- **user_complaints**:
  - [medium/reliability] HN Genspark AI Browser 讨论质疑浏览器式 AI 搜索会放大来源质量和事实核查问题。 (https://news.ycombinator.com/item?id=45423093)
  - [low/ux] HN 用户讨论批量导出 Genspark 到 Obsidian，反映生成内容需要再迁移和整理。 (https://news.ycombinator.com/item?id=45545933)
- **unique_design_choice**: 把搜索答案包装成 Sparkpage，而不是只返回聊天式回答。
- **what_it_doesnt_do**: 不保证生成页面里的所有来源都足以支撑结论。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.genspark.ai
  - https://news.ycombinator.com/item?id=45423093
  - https://news.ycombinator.com/item?id=45545933

### 044 Phind

- **category**: 研究/搜索类
- **url**: https://www.producthunt.com/products/phind
- **one_liner**: 开发者搜索问答 agent
- **evidence_level**: low_evidence
- **system_prompt_url**: unknown
- **task_type**: 为开发问题搜索网页、解释代码、给出带来源答案
- **trigger**: user_chat
- **input_modality**: text, code
- **output_modality**: text, citations, code
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Phind 公开资料显示搜索、代码回答和视觉答案等能力，但不公开工具注册表数量。
- **tools.examples**: web_search, code_answer, source_citation, visual_answer, followup
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: retrieval, citations, code_reasoning, answer_synthesis
- **memory**: conversation
- **model_used**: 自研 / 多模型路由
- **who_uses_it**: 开发者
- **killer_use_case**: 查编程问题并获得带来源的解释和代码片段
- **user_complaints**:
  - [medium/reliability] HN 讨论 Phind 2 时质疑 AI 搜索回答的来源覆盖和推理可靠性。 (https://news.ycombinator.com/item?id=43039308)
  - [medium/cost] HN cheap alternative 讨论反映用户把价格和可替代性作为主要比较点。 (https://news.ycombinator.com/item?id=39928124)
- **unique_design_choice**: 把搜索问答明确聚焦在开发者问题，而不是通用网页搜索。
- **what_it_doesnt_do**: 不直接修改用户代码库或运行本地测试。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.producthunt.com/products/phind
  - https://news.ycombinator.com/item?id=43039308
  - https://news.ycombinator.com/item?id=39928124
  - https://news.ycombinator.com/item?id=36469369

### 045 SciSpace Copilot

- **category**: 研究/搜索类
- **url**: https://typeset.io
- **one_liner**: 论文阅读研究 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 围绕论文 PDF 做解释、问答、引用和文献发现
- **trigger**: user_chat
- **input_modality**: text, pdf, paper
- **output_modality**: text, citations, summary
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: SciSpace 公开资料描述 Copilot、PDF reader、literature search 和 paraphraser，但未公开工具数量。
- **tools.examples**: paper_search, pdf_reader, copilot_qa, citation, summarize
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: pdf_grounding, retrieval, citation, paper_explanation
- **memory**: conversation + document_context
- **model_used**: unknown
- **who_uses_it**: 研究者 / 学生
- **killer_use_case**: 读论文时解释段落、方法和引用关系
- **user_complaints**:
  - [medium/reliability] G2 用户反馈 SciSpace 对复杂论文解释仍需要人工核对，不能替代专业阅读。 (https://www.g2.com/products/scispace/reviews)
  - [low/ux] Product Hunt 用户反馈论文工作流有用，但导出、格式和跨文献整理仍有摩擦。 (https://www.producthunt.com/products/scispace)
- **unique_design_choice**: 把 agent 上下文限定在论文 PDF、段落和引用网络上。
- **what_it_doesnt_do**: 不替用户判断论文质量或完成同行评审。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://typeset.io
  - https://typeset.io/copilot
  - https://www.g2.com/products/scispace/reviews
  - https://www.producthunt.com/products/scispace

### 046 Lex

- **category**: 写作/内容类
- **url**: https://lex.page
- **one_liner**: AI 写作编辑器
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在写作编辑器中生成、改写、续写和反馈文本
- **trigger**: user_chat / hotkey
- **input_modality**: text, document
- **output_modality**: text, document_edit
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Lex 公开资料显示编辑器内生成、改写、评论和协作能力，但未公开工具数量。
- **tools.examples**: autocomplete, rewrite, comment, outline, document_edit
- **control_flow.primary**: workflow
- **control_flow.features**: editor_context, inline_generation, rewrite, comments
- **memory**: document_context + conversation
- **model_used**: unknown
- **who_uses_it**: 写作者 / 编辑 / 内容团队
- **killer_use_case**: 在文档里直接续写、改写和获取编辑建议
- **user_complaints**:
  - [medium/capability] HN 融资讨论中用户质疑 AI 写作工具能否比通用 ChatGPT 提供足够差异化。 (https://news.ycombinator.com/item?id=37239923)
  - [medium/reliability] Product Hunt 评论页用户反馈写作工具仍需要人工把关语气和事实。 (https://www.producthunt.com/products/lex)
- **unique_design_choice**: 把 AI 放进最小化写作编辑器，而不是 campaign/SEO 工作流平台。
- **what_it_doesnt_do**: 不主打浏览器操作、外部系统动作或大规模内容分发。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://lex.page
  - https://www.producthunt.com/products/lex
  - https://news.ycombinator.com/item?id=37239923

### 047 Sudowrite

- **category**: 写作/内容类
- **url**: https://www.sudowrite.com
- **one_liner**: 小说创作 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 辅助小说作者进行续写、改写、头脑风暴和章节扩展
- **trigger**: user_chat
- **input_modality**: text, document
- **output_modality**: text, document_edit
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Sudowrite 公开产品暴露 Story Engine、Describe、Rewrite 等功能，但未给底层工具数量。
- **tools.examples**: Story_Engine, Describe, Rewrite, Brainstorm, Expand
- **control_flow.primary**: workflow
- **control_flow.features**: story_context, brainstorming, rewrite, chapter_generation
- **memory**: document_context + story_bible
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 小说作者 / 编剧
- **killer_use_case**: 根据已有故事设定生成下一段或章节草稿
- **user_complaints**:
  - [medium/capability] HN 早期讨论把 Sudowrite 视为 GPT-3 写作工具，担心输出同质化和作者控制权。 (https://news.ycombinator.com/item?id=24134441)
  - [medium/cost] Product Hunt 用户评论页反映价格和生成质量稳定性会影响长期使用。 (https://www.producthunt.com/products/sudowrite)
- **unique_design_choice**: 针对长篇虚构写作做 Story Engine，而不是通用营销文案生成。
- **what_it_doesnt_do**: 不保证生成文本具备原创性、连贯性或出版级质量。
- **confidence**: architecture=low, complaints=low, unique_design=high
- **sources**:
  - https://www.sudowrite.com
  - https://www.producthunt.com/products/sudowrite
  - https://news.ycombinator.com/item?id=24134441

### 048 Julius

- **category**: 数据分析类
- **url**: https://julius.ai
- **one_liner**: 聊天式数据分析 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 上传数据后用自然语言分析、画图、建模和解释结果
- **trigger**: user_chat
- **input_modality**: text, csv, spreadsheet, database, file
- **output_modality**: text, chart, code, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Julius 公开帮助文档展示上传文件、分析、可视化和 Python/R 相关能力，但未公开工具注册表。
- **tools.examples**: file_upload, python_analysis, chart_generator, statistical_model, data_cleaning
- **control_flow.primary**: react_loop
- **control_flow.features**: code_execution, dataframe_context, charting, file_outputs
- **memory**: conversation + file_context
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 业务分析师 / 学生 / 数据团队
- **killer_use_case**: 上传 CSV 后直接问问题并生成图表和解释
- **user_complaints**:
  - [medium/reliability] HN Julius AI 讨论质疑自动数据分析的统计正确性和可复现性。 (https://news.ycombinator.com/item?id=39849634)
  - [medium/capability] Product Hunt 评论页用户反馈复杂数据清洗和图表细节仍需要人工干预。 (https://www.producthunt.com/products/julius-ai)
- **unique_design_choice**: 把代码执行、图表和解释封装成面向非工程用户的数据聊天界面。
- **what_it_doesnt_do**: 不替代数据治理、统计审查或生产级 BI 权限管理。
- **confidence**: architecture=medium, complaints=low, unique_design=medium
- **sources**:
  - https://julius.ai
  - https://help.julius.ai
  - https://news.ycombinator.com/item?id=39849634
  - https://www.producthunt.com/products/julius-ai

### 049 LangGraph

- **category**: 多 agent 框架
- **url**: https://github.com/langchain-ai/langgraph
- **one_liner**: 状态图 agent 编排框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用状态图、节点、边、checkpoint 和 human-in-the-loop 编排 agent
- **trigger**: api_call
- **input_modality**: text, api_event, file
- **output_modality**: text, structured_output, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: LangGraph 是编排框架，工具由用户节点和外部 tool binding 定义，没有固定内置工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: StateGraph, node, edge, checkpoint, interrupt
- **control_flow.primary**: workflow
- **control_flow.features**: state_machine, checkpointing, interrupt, human_in_the_loop, multi_agent
- **memory**: checkpoint + user_defined
- **model_used**: model_agnostic
- **who_uses_it**: 开发者 / AI 平台团队
- **killer_use_case**: 把不稳定 agent loop 改造成可恢复、可观测的状态图
- **user_complaints**:
  - [medium/reliability] Interrupt() in a loop will cause extra resumes，循环中断恢复语义容易踩坑。 (https://github.com/langchain-ai/langgraph/issues/7780)
  - [medium/capability] Resuming after interrupt doesn't reuse prior task outputs when interrupt is in subgraph。 (https://github.com/langchain-ai/langgraph/issues/6792)
- **unique_design_choice**: 把 agent 控制流显式建模为状态图，并把 checkpoint/interrupt 当成一等概念。
- **what_it_doesnt_do**: 不是面向最终用户的 agent 产品；用户仍需设计状态、节点和工具。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/langchain-ai/langgraph
  - https://langchain-ai.github.io/langgraph/
  - https://github.com/langchain-ai/langgraph/issues/7780
  - https://github.com/langchain-ai/langgraph/issues/6792

### 050 CoCounsel

- **category**: 垂直行业类
- **url**: https://legal.thomsonreuters.com/en/products/cocounsel-core
- **one_liner**: 法律研究与文档 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为法律从业者检索法规案例、分析文档、起草和审查法律材料
- **trigger**: user_chat
- **input_modality**: text, legal_document, case_law, file
- **output_modality**: text, document, citations, draft
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Thomson Reuters 公开资料描述 legal research、drafting、document review 和 Westlaw/Practical Law 集成，未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: legal_research, document_review, case_law_search, drafting, citation_check
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, legal_citations, document_analysis, domain_guardrails, hitl
- **memory**: document_store + conversation + legal_retrieval
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 律师 / 法务 / 税务专业人士
- **killer_use_case**: 在法律数据库和客户文档上做研究、审查和初稿
- **user_complaints**:
  - [high/safety] HN CoCounsel 讨论质疑法律 AI 的引用可靠性和律师责任边界。 (https://news.ycombinator.com/item?id=40576238)
  - [medium/reliability] HN 基准讨论指出法律 agent 的评估不能只看答案，需要测试引用、推理和可复核性。 (https://news.ycombinator.com/item?id=45824664)
- **unique_design_choice**: 把法律检索数据库、文档审查和行业工作流合并成专业 agent。
- **what_it_doesnt_do**: 不应在无律师复核下输出最终法律意见。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://legal.thomsonreuters.com/en/products/cocounsel-core
  - https://news.ycombinator.com/item?id=40576238
  - https://news.ycombinator.com/item?id=45824664
