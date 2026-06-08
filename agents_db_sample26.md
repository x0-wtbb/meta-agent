# AI Agent 样本库（26 条整改版）

生成时间：2026-05-31 20:18:50 +0800

## 横向速览

| ID | Name | Category | Evidence | Control Flow | Built-in Tools | MCP/Plugin | Memory | Arch Conf | Compl Conf | URL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | Cursor | 编程类 | leaked | hybrid | 13 | 0 | conversation + file_system + codebase_index | medium | medium | [link](https://cursor.com/docs) |
| 002 | Claude Code | 编程类 | leaked | react_loop | 16 | 0 | conversation + file_system + CLAUDE.md | medium | medium | [link](https://code.claude.com/docs/en/overview) |
| 003 | Aider | 编程类 | primary_sources_ok | react_loop | -1 | 0 | conversation + file_system + git_history | high | high | [link](https://github.com/Aider-AI/aider) |
| 004 | Cline | 编程类 | primary_sources_ok | hybrid | 23 | 0 | conversation + file_system + memory_bank | high | high | [link](https://github.com/cline/cline) |
| 005 | Browser Use | 浏览器/操作系统操作类 | primary_sources_ok | react_loop | -1 | 0 | conversation + browser_state + file_system | high | high | [link](https://github.com/browser-use/browser-use) |
| 006 | Skyvern | 浏览器/操作系统操作类 | primary_sources_ok | workflow | -1 | 0 | file_system + workflow_state | high | high | [link](https://github.com/Skyvern-AI/skyvern) |
| 007 | Manus | 浏览器/操作系统操作类 | leaked | plan_then_execute | 29 | 0 | conversation + file_system | medium | medium | [link](https://manus.im) |
| 008 | Intercom Fin | 客服/对话类 | primary_sources_ok | workflow | -1 | 0 | vector_db + conversation + customer_context | medium | medium | [link](https://fin.ai) |
| 009 | Decagon | 客服/对话类 | low_evidence | workflow | -1 | 0 | vector_db + conversation + unknown | low | low | [link](https://decagon.ai) |
| 010 | Lindy | 个人助理类 | primary_sources_ok | workflow | -1 | 0 | conversation + app_state | medium | low | [link](https://www.lindy.ai) |
| 011 | Perplexity | 研究/搜索类 | primary_sources_ok | plan_then_execute | -1 | 0 | conversation | low | medium | [link](https://www.perplexity.ai) |
| 012 | GPT Researcher | 研究/搜索类 | primary_sources_ok | plan_then_execute | -1 | 0 | conversation + vector_db | high | high | [link](https://github.com/assafelovic/gpt-researcher) |
| 013 | STORM | 研究/搜索类 | primary_sources_ok | multi_agent | -1 | 0 | vector_db | high | high | [link](https://github.com/stanford-oval/storm) |
| 014 | Jasper Agents | 写作/内容类 | primary_sources_ok | workflow | -1 | 0 | file_system + brand_knowledge + unknown | low | medium | [link](https://www.jasper.ai/agents) |
| 015 | PandasAI | 数据分析类 | primary_sources_ok | react_loop | -1 | 0 | conversation + vector_db | high | high | [link](https://github.com/sinaptik-ai/pandas-ai) |
| 016 | CrewAI | 多 agent 框架 | primary_sources_ok | multi_agent | -1 | 0 | conversation + vector_db + file_system | high | high | [link](https://github.com/crewAIInc/crewAI) |
| 017 | AutoGen | 多 agent 框架 | primary_sources_ok | multi_agent | -1 | 0 | conversation + user_defined | high | high | [link](https://github.com/microsoft/autogen) |
| 018 | Dify | 开发框架本身 | primary_sources_ok | workflow | -1 | 0 | conversation + vector_db | high | high | [link](https://github.com/langgenius/dify) |
| 019 | Coze / 扣子 | 开发框架本身 | primary_sources_ok | workflow | -1 | 0 | conversation + vector_db | medium | medium | [link](https://www.coze.cn) |
| 020 | AgentGPT | 个人助理类 | archived | react_loop | 7 | 0 | conversation | high | high | [link](https://github.com/reworkd/AgentGPT) |
| 021 | Harvey | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | vector_db + document_store + conversation | medium | low | [link](https://www.harvey.ai) |
| 022 | Claygent / Clay | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | table_state + CRM + conversation | medium | medium | [link](https://www.clay.com) |
| 023 | 智谱 AutoGLM | 浏览器/操作系统操作类 | primary_sources_ok | react_loop | -1 | 0 | conversation + screen_state | medium | high | [link](https://github.com/zai-org/Open-AutoGLM) |
| 024 | ChatDev | 多 agent 框架 | primary_sources_ok | multi_agent | -1 | 0 | conversation + file_system | high | medium | [link](https://github.com/OpenBMB/ChatDev) |
| 025 | BabyAGI | 个人助理类 | legacy | react_loop | -1 | 0 | vector_db + conversation | medium | medium | [link](https://github.com/yoheinakajima/babyagi) |
| 026 | Adept ACT-1 | 浏览器/操作系统操作类 | legacy | react_loop | -1 | 0 | unknown | medium | medium | [link](https://www.adept.ai/blog/act-1) |

## 完整条目

### 001 Cursor

- **category**: 编程类
- **url**: https://cursor.com/docs
- **one_liner**: IDE 内代码修改 agent
- **evidence_level**: leaked
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Cursor%20Prompts/Agent%20Prompt%202025-09-03.txt
- **task_type**: 在 IDE 中理解代码库、生成补丁、运行检查
- **trigger**: user_chat
- **input_modality**: text, file, codebase, image
- **output_modality**: text, code_diff, action
- **tools.built_in_count**: 13
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: x1xhlol 泄露的 Cursor Agent Tools JSON 中统计到 13 个内置工具；MCP 为用户动态配置，未给固定数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: codebase_search, read_file, edit_file, run_terminal_cmd, web_search
- **control_flow.primary**: hybrid
- **control_flow.features**: planning, react_loop, codebase_index, rules, mcp
- **memory**: conversation + file_system + codebase_index
- **model_used**: 多模型路由
- **who_uses_it**: 开发者
- **killer_use_case**: 在现有项目里跨文件实现功能或修 bug
- **user_complaints**:
  - [high/cost] 用户抱怨新版计费和 fast request 用量难预测，Agent 任务很快消耗额度。 (https://forum.cursor.com/t/cursor-usage-spikes-are-becoming-impossible-to-explain/161244)
  - [medium/reliability] 用户反馈 Agent 有时会改错文件或扩大编辑范围，需要反复审 diff。 (https://forum.cursor.com/t/cursor-deleted-wiped-my-whole-hard-drive/161468)
- **unique_design_choice**: 把聊天、代码索引、规则、MCP 和编辑器 diff 合在同一个 IDE 工作面里。
- **what_it_doesnt_do**: 不把主要体验设计成无人值守的云端任务队列。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://cursor.com/docs
  - https://cursor.com/docs/rules
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Cursor%20Prompts/Agent%20Tools%20v1.0.json
  - https://github.com/elder-plinius/L1B3RT4S/blob/main/CURSOR.mkd
  - https://www.producthunt.com/products/cursor
  - https://forum.cursor.com/t/cursor-usage-spikes-are-becoming-impossible-to-explain/161244
  - https://forum.cursor.com/t/cursor-deleted-wiped-my-whole-hard-drive/161468

### 002 Claude Code

- **category**: 编程类
- **url**: https://code.claude.com/docs/en/overview
- **one_liner**: 终端里的代码 agent
- **evidence_level**: leaked
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Anthropic/Claude%20Code/Prompt.txt
- **task_type**: 在本地仓库中读写文件、运行命令、完成代码任务
- **trigger**: user_chat
- **input_modality**: text, file, codebase
- **output_modality**: text, code_diff, action
- **tools.built_in_count**: 16
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: x1xhlol 泄露的 Claude Code Tools.json 中统计到 16 个内置工具；MCP server 数量由用户配置。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Task, TodoWrite, Read, Edit, Bash
- **control_flow.primary**: react_loop
- **control_flow.features**: planning, task_list, sub_agents, permission_gate, mcp
- **memory**: conversation + file_system + CLAUDE.md
- **model_used**: claude
- **who_uses_it**: 开发者
- **killer_use_case**: 让 Claude 在终端里完成多步代码修改并运行验证命令
- **user_complaints**:
  - [high/cost] 用户抱怨长任务 token 成本高，命令行会话很快撞到用量或预算上限。 (https://github.com/anthropics/claude-code/issues/60529)
  - [medium/ux] 用户反馈权限确认、TodoWrite 任务推进和工具调用失败会打断长任务。 (https://github.com/anthropics/claude-code/issues/57019)
- **unique_design_choice**: 用 CLAUDE.md、Task 子代理和 TodoWrite 把项目约定与任务进度显式放进终端 agent 环境。
- **what_it_doesnt_do**: 默认不绕过本地权限直接执行高风险操作。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://code.claude.com/docs/en/overview
  - https://docs.anthropic.com/en/docs/claude-code/memory
  - https://www.anthropic.com/engineering/claude-code-best-practices
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Anthropic/Claude%20Code/Tools.json
  - https://github.com/anthropics/claude-code/issues/60529
  - https://github.com/anthropics/claude-code/issues/57019

### 003 Aider

- **category**: 编程类
- **url**: https://github.com/Aider-AI/aider
- **one_liner**: Git 友好的结对编程 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/Aider-AI/aider/blob/main/aider/coders/base_prompts.py
- **task_type**: 在命令行里按聊天指令修改仓库文件并提交 git diff
- **trigger**: user_chat
- **input_modality**: text, file, codebase, voice
- **output_modality**: text, code_diff, git_commit
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Aider 以 coder/edit-format、repo map、git 与 shell 组合运行；源码未暴露一个稳定工具注册表。
- **tools.examples**: repo_map, edit_file, git_diff, run_tests, lint_command
- **control_flow.primary**: react_loop
- **control_flow.features**: repo_map, diff_application, git_integration, voice_input
- **memory**: conversation + file_system + git_history
- **model_used**: 多模型路由
- **who_uses_it**: 开发者
- **killer_use_case**: 在终端里让模型直接改文件并用 git 追踪每步变化
- **user_complaints**:
  - [medium/reliability] SEARCH/REPLACE block failed to match，复杂补丁会因为上下文不匹配而应用失败。 (https://github.com/Aider-AI/aider/issues/3651)
  - [medium/capability] 用户请求自动压缩和淘汰旧上下文，说明大仓库会话容易被上下文挤爆。 (https://github.com/Aider-AI/aider/issues/5071)
- **unique_design_choice**: 把 repo map 作为代码库压缩表示，让 CLI agent 在有限上下文里定位文件。
- **what_it_doesnt_do**: 不提供完整 IDE UI，也不主打浏览器或云端自动化。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/Aider-AI/aider
  - https://aider.chat/docs/
  - https://github.com/Aider-AI/aider/blob/main/aider/coders/base_prompts.py
  - https://github.com/Aider-AI/aider/issues/3651
  - https://github.com/Aider-AI/aider/issues/5071

### 004 Cline

- **category**: 编程类
- **url**: https://github.com/cline/cline
- **one_liner**: VS Code 开源编码 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/cline/cline/tree/main/apps/vscode/src/core/prompts/system-prompt
- **task_type**: 在 VS Code 中读取项目、编辑文件、运行命令、用浏览器验证
- **trigger**: user_chat
- **input_modality**: text, file, codebase, screenshot
- **output_modality**: text, code_diff, action
- **tools.built_in_count**: 23
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: 从 Cline 源码 apps/vscode/src/core/prompts/system-prompt/tools 下排除 index/init 后统计 23 个内置工具；MCP 动态接入。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: read_file, replace_in_file, execute_command, browser_action, use_mcp_tool
- **control_flow.primary**: hybrid
- **control_flow.features**: dual_mode, planning, hitl, mcp, browser_validation
- **memory**: conversation + file_system + memory_bank
- **model_used**: 多模型路由
- **who_uses_it**: 开发者
- **killer_use_case**: 在编辑器里让 agent 计划、修改、运行、验证一个开发任务
- **user_complaints**:
  - [high/reliability] Fix File Editing Tool Reliability，用户集中反馈 replace_in_file/write_to_file 和 diff 失败。 (https://github.com/cline/cline/issues/4384)
  - [medium/cost] Token Usage Analytics and Cost Tracking，用户需要更清楚地看见 token 与成本。 (https://github.com/cline/cline/issues/4540)
- **unique_design_choice**: 显式区分 Plan 与 Act，并把工具、MCP、规则、Memory Bank 放进开源 prompt 体系。
- **what_it_doesnt_do**: 默认不无提示地执行所有工具调用，强调用户批准。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/cline/cline
  - https://docs.cline.bot/core-workflows/plan-and-act
  - https://docs.cline.bot/tools-reference/all-cline-tools
  - https://github.com/cline/cline/tree/main/apps/vscode/src/core/prompts/system-prompt
  - https://github.com/cline/cline/issues/4384
  - https://github.com/cline/cline/issues/4540

### 005 Browser Use

- **category**: 浏览器/操作系统操作类
- **url**: https://github.com/browser-use/browser-use
- **one_liner**: 网页操作自动化 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/browser-use/browser-use/blob/main/browser_use/agent/system_prompts/system_prompt.md
- **task_type**: 用自然语言驱动浏览器打开网页、点击、输入、提取结果
- **trigger**: api_call
- **input_modality**: text, file, browser_state, screenshot
- **output_modality**: action, text, structured_output, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Browser Use 使用 registry action 机制，核心浏览器动作由版本和自定义 action 决定，官方未给固定内置数量。
- **tools.examples**: navigate, click, input_text, scroll, extract_content
- **control_flow.primary**: react_loop
- **control_flow.features**: browser_state, vision, hitl, structured_actions
- **memory**: conversation + browser_state + file_system
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 自动化工程师
- **killer_use_case**: 把网页流程包装成可调用的自动化任务
- **user_complaints**:
  - [high/reliability] CDP connection instability causing indefinite hangs，远程浏览器会话会卡死。 (https://github.com/browser-use/browser-use/issues/4579)
  - [medium/reliability] BrowserSession 在 headless Linux 上 watchdog timeout，部署环境差异会导致超时。 (https://github.com/browser-use/browser-use/issues/4471)
- **unique_design_choice**: 把浏览器状态转成 agent 可操作的结构化动作空间，并提供云端浏览器会话。
- **what_it_doesnt_do**: 不保证任意网站都能绕过反自动化、验证码或登录限制。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/browser-use/browser-use
  - https://docs.browser-use.com/cloud/agent/quickstart
  - https://docs.browser-use.com/cloud/agent/human-in-the-loop
  - https://github.com/browser-use/browser-use/blob/main/browser_use/agent/system_prompts/system_prompt.md
  - https://news.ycombinator.com/item?id=43173378
  - https://github.com/browser-use/browser-use/issues/4579

### 006 Skyvern

- **category**: 浏览器/操作系统操作类
- **url**: https://github.com/Skyvern-AI/skyvern
- **one_liner**: 视觉网页流程 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/Skyvern-AI/skyvern/blob/main/skyvern/forge/prompts.py
- **task_type**: 在网页上执行表单填写、数据提取、下载和多步工作流
- **trigger**: api_call
- **input_modality**: text, screenshot, browser_state, file
- **output_modality**: action, structured_output, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Skyvern 把浏览器动作、视觉观察和工作流 block 组合使用；公开 docs 未列固定内置工具总数。
- **tools.examples**: browser_action, vision_observer, workflow_blocks, data_extraction, webhook
- **control_flow.primary**: workflow
- **control_flow.features**: vision, workflow_blocks, hitl, browser_actions
- **memory**: file_system + workflow_state
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 运营自动化团队
- **killer_use_case**: 自动完成没有稳定 API 的网页后台流程
- **user_complaints**:
  - [medium/ux] Local quickstart and repo install not working，用户卡在本地安装。 (https://github.com/Skyvern-AI/skyvern/issues/5756)
  - [medium/reliability] Quickstart spam-installing all different versions of packages，依赖安装会失控。 (https://github.com/Skyvern-AI/skyvern/issues/3806)
- **unique_design_choice**: 少依赖 CSS selector，更多依赖截图/视觉状态和工作流节点。
- **what_it_doesnt_do**: 不把网页自动化简化成固定 selector 脚本生成器。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/Skyvern-AI/skyvern
  - https://docs.skyvern.com/
  - https://news.ycombinator.com/item?id=41936745
  - https://github.com/Skyvern-AI/skyvern/issues/5756
  - https://github.com/Skyvern-AI/skyvern/issues/3806

### 007 Manus

- **category**: 浏览器/操作系统操作类
- **url**: https://manus.im
- **one_liner**: 通用任务执行 agent
- **evidence_level**: leaked
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Manus%20Agent%20Tools%20%26%20Prompt/Prompt.txt
- **task_type**: 接收开放式任务后在浏览器、文件、shell 环境中完成交付物
- **trigger**: user_chat
- **input_modality**: text, file
- **output_modality**: text, file, action, web_page
- **tools.built_in_count**: 29
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: x1xhlol 泄露的 Manus tools.json 中统计到 29 个工具，覆盖 message/file/shell/browser/search/deploy/page。
- **tools.examples**: browser_navigate, file_write, shell_exec, info_search_web, deploy_apply_deployment
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: planning, browser_actions, shell, file_system, deployment
- **memory**: conversation + file_system
- **model_used**: unknown
- **who_uses_it**: 普通人 / 知识工作者
- **killer_use_case**: 把研究、网页操作、文件整理合成一个可交付任务
- **user_complaints**:
  - [medium/reliability] 中文测评提到热度过后出现不受待见，主要问题是可用性、稳定性和结果复核。 (https://36kr.com/p/3210132731478918)
  - [medium/ux] 用户体验讨论集中在等待名单、长任务不稳定和交付结果需要人工检查。 (https://www.thepaper.cn/newsDetail_forward_30377032)
- **unique_design_choice**: 把浏览器、shell、文件、搜索和部署工具放进一个通用任务沙箱，目标是直接交付文件或页面。
- **what_it_doesnt_do**: 公开资料没有足够细节说明底层模型、评估体系和长期记忆机制。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://manus.im
  - https://docs.manus.im/
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/Manus%20Agent%20Tools%20%26%20Prompt/tools.json
  - https://36kr.com/p/3210132731478918
  - https://www.thepaper.cn/newsDetail_forward_30377032
  - https://hub.baai.ac.cn/view/45643
  - https://hub.baai.ac.cn/view/45725

### 008 Intercom Fin

- **category**: 客服/对话类
- **url**: https://fin.ai
- **one_liner**: 客服问答与升级 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 基于知识库和客户上下文回答支持问题、触发流程、升级人工
- **trigger**: event_driven
- **input_modality**: text, conversation, knowledge_base
- **output_modality**: text, handoff, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Fin docs 描述 knowledge sources、procedures、actions 和 handoff，但未给固定工具总数；第三方集成数量动态变化。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: knowledge_sources, procedures, Fin Actions, workflow_handoff, reporting
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, handoff, actions, guardrails, analytics
- **memory**: vector_db + conversation + customer_context
- **model_used**: 自研 / unknown
- **who_uses_it**: 客服团队 / 客户支持负责人
- **killer_use_case**: 用现有帮助文档自动处理一线客服问题
- **user_complaints**:
  - [high/reliability] 用户担心 AI agent 会答错或幻觉，必须整理好知识库和升级规则。 (https://www.reddit.com/r/SaaS/comments/1isn427/pros_and_cons_of_intercom_ai_agent/)
  - [medium/cost] 用户反馈 Intercom/Fin 成本高，按 seat 和 resolution 计费让小团队有压力。 (https://www.reddit.com/r/SaaS/comments/1isn427/pros_and_cons_of_intercom_ai_agent/)
- **unique_design_choice**: 把知识源、流程、升级规则和 outcome 计费放在客服系统内部。
- **what_it_doesnt_do**: 不适合在缺少可靠支持内容时直接承担高风险决策。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://fin.ai
  - https://www.intercom.com/help/en/collections/6485365-fin-ai-agent
  - https://www.intercom.com/help/en/articles/9440354-knowledge-sources-to-power-ai-agents-and-self-serve-support
  - https://www.intercom.com/help/en/articles/9569407-fin-ai-agent-actions-beta
  - https://www.reddit.com/r/SaaS/comments/1isn427/pros_and_cons_of_intercom_ai_agent/

### 009 Decagon

- **category**: 客服/对话类
- **url**: https://decagon.ai
- **one_liner**: 企业客服自动化 agent
- **evidence_level**: low_evidence
- **system_prompt_url**: unknown
- **task_type**: 面向企业支持场景回答客户问题并调用后台系统处理请求
- **trigger**: event_driven
- **input_modality**: text, conversation, knowledge_base
- **output_modality**: text, handoff, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Decagon 公开资料只披露企业集成、知识和行动能力，没有公开工具清单；集成数量按客户定制。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: help_center_search, ticketing_system, CRM, custom_actions, handoff
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, enterprise_integrations, handoff, analytics
- **memory**: vector_db + conversation + unknown
- **model_used**: unknown
- **who_uses_it**: 客服团队 / 企业运营团队
- **killer_use_case**: 处理高频客服请求并把复杂请求转给人工或系统流程
- **user_complaints**:
  - [high/ux] Reddit 用户说 Decagon bot 无法创建工单或连接真人客服，订阅问题被卡住。 (https://www.reddit.com/r/Substack/comments/1hhzyoz)
  - [medium/other] CX 讨论提醒 Decagon 生态锁定风险真实存在，迁移出客服平台会很痛。 (https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/)
- **unique_design_choice**: 公开资料强调企业级定制和系统集成，而不是自助式 bot builder。
- **what_it_doesnt_do**: 公开资料不足以验证 prompt、工具清单、长期记忆和失败恢复设计；后续 100 案例质检应优先替换。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://decagon.ai
  - https://a16z.com/announcement/investing-in-decagon/
  - https://www.forbes.com/companies/decagon/
  - https://www.theinformation.com/articles/customer-support-ai-startup-decagon-talks-raise-4-billion-valuation/
  - https://www.reddit.com/r/Substack/comments/1hhzyoz
  - https://www.reddit.com/r/CustomerSuccess/comments/1tputte/sierra_decagon_or_something_else_whats_everyone/

### 010 Lindy

- **category**: 个人助理类
- **url**: https://www.lindy.ai
- **one_liner**: 跨应用个人助理 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 基于日历、邮箱、CRM、表单等应用触发个人和团队自动化
- **trigger**: scheduled / event_driven / user_chat
- **input_modality**: text, email, calendar_event, file, form
- **output_modality**: text, action, task, calendar_event
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Lindy docs 披露 app integrations、trigger、action 和 webhook，但未给固定工具数量；连接器数量持续变化。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Gmail, Google Calendar, Slack, HubSpot, webhook
- **control_flow.primary**: workflow
- **control_flow.features**: scheduled, event_driven, hitl, app_integrations, multi_step_automation
- **memory**: conversation + app_state
- **model_used**: unknown
- **who_uses_it**: 创始人 / 销售 / 运营 / 普通知识工作者
- **killer_use_case**: 把邮件、会议、CRM 更新和提醒串成自动化助理
- **user_complaints**:
  - [medium/ux] 用户评论集中在配置工作流要花时间，第一次把触发器和动作串起来有学习成本。 (https://www.producthunt.com/products/lindy)
  - [medium/safety] 社区反馈高风险自动化仍需要人工确认，否则邮件、日历、CRM 动作容易出错。 (https://www.producthunt.com/products/lindy)
- **unique_design_choice**: 把 agent 包装成可触发的 Lindy，而不是只在聊天框里被动回答。
- **what_it_doesnt_do**: 不把所有能力暴露成开发者框架；更偏产品化工作流。
- **confidence**: architecture=medium, complaints=low, unique_design=high
- **sources**:
  - https://www.lindy.ai
  - https://docs.lindy.ai
  - https://www.producthunt.com/products/lindy

### 011 Perplexity

- **category**: 研究/搜索类
- **url**: https://www.perplexity.ai
- **one_liner**: 带引用的搜索问答 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 搜索网页、综合来源、给出带引用的答案或研究摘要
- **trigger**: user_chat
- **input_modality**: text, file
- **output_modality**: text, citations
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Perplexity 公开 FAQ 披露搜索、文件、空间等能力，但未公开底层工具注册表或固定工具数量。
- **tools.examples**: web_search, source_retrieval, citation, file_analysis, spaces
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: retrieval, citations, source_ranking, answer_synthesis
- **memory**: conversation
- **model_used**: 多模型路由
- **who_uses_it**: 普通人 / 研究者 / 产品经理
- **killer_use_case**: 快速查资料并获得可点击来源
- **user_complaints**:
  - [high/reliability] 用户抱怨引用有时并不能支撑答案，需要逐条打开来源核查。 (https://www.producthunt.com/products/perplexity-ai)
  - [medium/capability] HN 讨论把开源 Perplexity 类产品的难点放在检索质量、引用质量和答案校验上。 (https://news.ycombinator.com/item?id=39759181)
- **unique_design_choice**: 把搜索结果、答案和引用作为核心交互，而不是把网页搜索藏成后台工具。
- **what_it_doesnt_do**: 不保证引用等同于事实核验，也不替代专业审稿。
- **confidence**: architecture=low, complaints=medium, unique_design=high
- **sources**:
  - https://www.perplexity.ai
  - https://www.perplexity.ai/hub/faq
  - https://www.producthunt.com/products/perplexity-ai
  - https://news.ycombinator.com/item?id=39759181

### 012 GPT Researcher

- **category**: 研究/搜索类
- **url**: https://github.com/assafelovic/gpt-researcher
- **one_liner**: 开源深度研究 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/prompts.py
- **task_type**: 围绕研究问题搜索资料、整理来源、生成长报告
- **trigger**: user_chat
- **input_modality**: text, url, file
- **output_modality**: text, report, citations, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: GPT Researcher 的 retriever、scraper、writer 等由配置和 provider 决定，docs 未给固定工具总数。
- **tools.examples**: web_search, scraper, retriever, writer, citation_manager
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: planning, researcher_writer_split, retrieval, citation
- **memory**: conversation + vector_db
- **model_used**: 多模型路由
- **who_uses_it**: 研究者 / 开发者 / 分析师
- **killer_use_case**: 用开源代码生成带来源的研究报告
- **user_complaints**:
  - [high/reliability] Report Generator Halluzinates Sources，用户报告生成报告会编造来源。 (https://github.com/assafelovic/gpt-researcher/issues/1572)
  - [medium/safety] 用户提出需要 trust layer 来评估自动研究来源可信度。 (https://github.com/assafelovic/gpt-researcher/issues/1732)
- **unique_design_choice**: 把研究拆成 planner/researcher/writer/editor 等角色，也支持多 agent 版本。
- **what_it_doesnt_do**: 不保证所有来源权威，也不替代人工事实核查。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/assafelovic/gpt-researcher
  - https://docs.gptr.dev/
  - https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/prompts.py
  - https://github.com/assafelovic/gpt-researcher/issues/1572
  - https://github.com/assafelovic/gpt-researcher/issues/1732

### 013 STORM

- **category**: 研究/搜索类
- **url**: https://github.com/stanford-oval/storm
- **one_liner**: 维基式文章研究 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/stanford-oval/storm/blob/main/knowledge_storm/collaborative_storm/modules/co_storm_agents.py
- **task_type**: 围绕主题检索资料、模拟提问、生成带引用的长文章
- **trigger**: user_chat
- **input_modality**: text
- **output_modality**: text, article, citations
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: STORM 将 retriever、question asker、outline 和 writer 作为模块组合，公开代码不是固定工具注册表。
- **tools.examples**: retriever, question_asker, outline_generator, article_writer, citation_manager
- **control_flow.primary**: multi_agent
- **control_flow.features**: perspective_simulation, retrieval, outline, citation
- **memory**: vector_db
- **model_used**: 多模型路由
- **who_uses_it**: 研究者 / 学生 / 内容团队
- **killer_use_case**: 从零生成结构化、可追溯来源的主题综述
- **user_complaints**:
  - [medium/ux] GoogleSearch class 在用户环境里持续 TypeError，安装和 provider 适配容易出错。 (https://github.com/stanford-oval/storm/issues/333)
  - [medium/reliability] DuckDuckGoSearchRM is not working，外部检索模块变动会影响结果。 (https://github.com/stanford-oval/storm/issues/231)
- **unique_design_choice**: 用多个视角的提问者模拟资料采访，再汇总为文章大纲和正文。
- **what_it_doesnt_do**: 不面向实时网页操作或企业工作流自动化。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/stanford-oval/storm
  - https://arxiv.org/abs/2402.14207
  - https://github.com/stanford-oval/storm/blob/main/knowledge_storm/collaborative_storm/modules/co_storm_agents.py
  - https://github.com/stanford-oval/storm/issues/333
  - https://github.com/stanford-oval/storm/issues/231

### 014 Jasper Agents

- **category**: 写作/内容类
- **url**: https://www.jasper.ai/agents
- **one_liner**: 营销内容工作流 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 按品牌语气和营销流程生成、改写、复用内容
- **trigger**: user_chat
- **input_modality**: text, brand_assets, file
- **output_modality**: text, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Jasper Agents 与 Jasper MCP/API 披露内容生成、知识、品牌语气等动作，但未公开完整工具清单。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: generate_content, query_knowledge, apply_brand_voice, rewrite_content, optimize_for_search
- **control_flow.primary**: workflow
- **control_flow.features**: brand_voice, knowledge_grounding, approval, campaign_steps
- **memory**: file_system + brand_knowledge + unknown
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 市场团队 / 内容团队
- **killer_use_case**: 把品牌资料转成可发布的营销文案和 campaign 资产
- **user_complaints**:
  - [medium/capability] 用户反馈输出容易显得通用或重复，品牌语气需要持续调校。 (https://www.producthunt.com/products/jasper)
  - [medium/cost] 社区评论经常把 Jasper 的价格和小团队性价比列为主要顾虑。 (https://www.producthunt.com/products/jasper)
- **unique_design_choice**: 围绕品牌知识和营销流程约束生成，而不是开放式通用聊天。
- **what_it_doesnt_do**: 不主打代码执行、浏览器操作或复杂外部系统自动化。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.jasper.ai/agents
  - https://help.jasper.ai
  - https://developers.jasper.ai/
  - https://www.producthunt.com/products/jasper

### 015 PandasAI

- **category**: 数据分析类
- **url**: https://github.com/sinaptik-ai/pandas-ai
- **one_liner**: 数据表聊天分析 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/sinaptik-ai/pandas-ai/blob/main/pandasai/core/prompts/generate_system_message.py
- **task_type**: 把自然语言问题转成 pandas/SQL 分析、图表和解释
- **trigger**: user_chat
- **input_modality**: text, csv, dataframe, database
- **output_modality**: text, chart, code, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: PandasAI 通过生成 Python/SQL 并执行来完成分析，源码没有稳定公开工具注册表。
- **tools.examples**: python_executor, SQL_query, chart_generator, dataframe_schema, vector_db_docs
- **control_flow.primary**: react_loop
- **control_flow.features**: code_generation, execution, error_correction, data_schema
- **memory**: conversation + vector_db
- **model_used**: 多模型路由
- **who_uses_it**: 数据分析师 / 开发者 / 业务人员
- **killer_use_case**: 直接问数据表问题并生成分析代码或图表
- **user_complaints**:
  - [high/safety] Path Traversal in Chart Creation，图表文件生成暴露安全边界问题。 (https://github.com/sinaptik-ai/pandas-ai/issues/1887)
  - [medium/reliability] Agent ignores Conversation History，用户报告 SQL prompt 缺 placeholder 导致会话记忆失效。 (https://github.com/sinaptik-ai/pandas-ai/issues/1856)
- **unique_design_choice**: 让 LLM 生成可执行分析代码，并用错误修正 prompt 处理执行失败。
- **what_it_doesnt_do**: 不承诺替代数据建模、权限治理或人工统计判断。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/sinaptik-ai/pandas-ai
  - https://docs.pandas-ai.com/v3/agent
  - https://github.com/sinaptik-ai/pandas-ai/blob/main/pandasai/core/prompts/generate_system_message.py
  - https://github.com/sinaptik-ai/pandas-ai/issues/1887
  - https://github.com/sinaptik-ai/pandas-ai/issues/1856

### 016 CrewAI

- **category**: 多 agent 框架
- **url**: https://github.com/crewAIInc/crewAI
- **one_liner**: 角色化多 agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/crewAIInc/crewAI/blob/main/lib/crewai/src/crewai/utilities/prompts.py
- **task_type**: 用 agents、tasks、crews、flows 组织多角色协作任务
- **trigger**: api_call
- **input_modality**: text, file, api_event
- **output_modality**: text, file, action, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: CrewAI 的工具由用户、工具库和 MCP 动态接入；框架源码没有固定内置工具总数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Agent, Task, Crew, Flow, BaseTool
- **control_flow.primary**: multi_agent
- **control_flow.features**: roles, task_delegation, memory, hierarchical_manager, flows
- **memory**: conversation + vector_db + file_system
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 自动化团队
- **killer_use_case**: 把业务流程拆成多个角色和任务链执行
- **user_complaints**:
  - [high/safety] Tool re-execution on task retry has no idempotency guard，重试可能重复付款、发邮件或交易。 (https://github.com/crewAIInc/crewAI/issues/5802)
  - [medium/ux] 用户要求 per-step agent execution tracing，说明复杂任务调试和观测不足。 (https://github.com/crewAIInc/crewAI/issues/5817)
- **unique_design_choice**: 强制把角色、目标、任务和流程显式建模，降低随手写 prompt 的自由度。
- **what_it_doesnt_do**: 不是单一开箱产品，用户仍要设计流程和工具。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/crewAIInc/crewAI
  - https://docs.crewai.com/concepts/agents
  - https://docs.crewai.com/concepts/crews
  - https://github.com/crewAIInc/crewAI/blob/main/lib/crewai/src/crewai/utilities/prompts.py
  - https://github.com/crewAIInc/crewAI/blob/main/lib/crewai/src/crewai/translations/en.json
  - https://github.com/crewAIInc/crewAI/issues/5802

### 017 AutoGen

- **category**: 多 agent 框架
- **url**: https://github.com/microsoft/autogen
- **one_liner**: 微软多 agent 对话框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/microsoft/autogen/blob/main/python/packages/autogen-agentchat/src/autogen_agentchat/agents/_assistant_agent.py
- **task_type**: 用多个可工具调用的 agent 通过消息传递协同完成任务
- **trigger**: api_call
- **input_modality**: text, file, api_event
- **output_modality**: text, code, action, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: AutoGen 以 agent、tools、teams 和 code executor 组合构建，工具数量由用户传入和扩展决定。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: AssistantAgent, UserProxyAgent, GroupChat, code_executor, tool_call
- **control_flow.primary**: multi_agent
- **control_flow.features**: message_passing, group_chat, human_feedback, tool_execution, termination_conditions
- **memory**: conversation + user_defined
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 研究者
- **killer_use_case**: 快速实验多 agent 对话、代码执行和工具调用模式
- **user_complaints**:
  - [medium/reliability] 用户提出 deterministic loop-breaking，因为 GroupChat/agent 编排可能陷入循环。 (https://github.com/microsoft/autogen/issues/7409)
  - [medium/ux] Async initiate chat 比同步流程更容易被 human input feedback 打断。 (https://github.com/microsoft/autogen/issues/3575)
- **unique_design_choice**: 把 agent 协作建模为可编程消息协议和 group chat。
- **what_it_doesnt_do**: 不直接提供一个面向最终用户的完整应用。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/microsoft/autogen
  - https://microsoft.github.io/autogen/
  - https://github.com/microsoft/autogen/blob/main/python/packages/autogen-agentchat/src/autogen_agentchat/agents/_assistant_agent.py
  - https://github.com/microsoft/autogen/issues/7409
  - https://github.com/microsoft/autogen/issues/3575

### 018 Dify

- **category**: 开发框架本身
- **url**: https://github.com/langgenius/dify
- **one_liner**: 开源 LLM 应用平台
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/langgenius/dify/blob/main/api/core/agent/prompt/template.py
- **task_type**: 通过 Agent、Chatflow、Workflow、知识库和插件构建 LLM 应用
- **trigger**: api_call / user_chat / event_driven
- **input_modality**: text, file, image, audio, api_event
- **output_modality**: text, action, file, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Dify 通过插件、模型 provider、workflow node 和工具市场扩展，官方未给固定总数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: workflow_node, knowledge_base, tool_plugin, model_provider, conversation_variables
- **control_flow.primary**: workflow
- **control_flow.features**: visual_workflow, rag, plugins, agent_strategy, api_publishing
- **memory**: conversation + vector_db
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 产品经理 / 企业内部工具团队
- **killer_use_case**: 低代码搭建带知识库和工具调用的企业 AI 应用
- **user_complaints**:
  - [high/reliability] Plugin upgrade does not update existing workflow references，升级后会静默工具失败。 (https://github.com/langgenius/dify/issues/36215)
  - [medium/ux] Qdrant connection refused after Dify upgrade，自托管升级会触发外部服务连接问题。 (https://github.com/langgenius/dify/issues/36283)
- **unique_design_choice**: 把 Agent、RAG、Workflow、插件、API 发布合成一个可视化应用平台。
- **what_it_doesnt_do**: 不替用户自动决定业务流程；流程图和工具仍需人工设计。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/langgenius/dify
  - https://docs.dify.ai/en/use-dify/getting-started/introduction
  - https://docs.dify.ai/en/develop-plugin/dev-guides-and-walkthroughs/agent-strategy-plugin
  - https://github.com/langgenius/dify/blob/main/api/core/agent/prompt/template.py
  - https://github.com/langgenius/dify/issues/36215

### 019 Coze / 扣子

- **category**: 开发框架本身
- **url**: https://www.coze.cn
- **one_liner**: 字节系 agent 搭建平台
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用工作流、插件、知识库和发布渠道搭建对话式 agent
- **trigger**: user_chat / api_call / event_driven
- **input_modality**: text, file, image, voice
- **output_modality**: text, action, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Coze/扣子通过插件、工作流、知识库、数据库和发布渠道扩展；公开文档未给固定工具总数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: workflow, plugin, knowledge_base, database, publish_channel
- **control_flow.primary**: workflow
- **control_flow.features**: visual_workflow, plugins, knowledge_base, multi_channel_publish, bot_builder
- **memory**: conversation + vector_db
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 开发者 / 运营 / 内容团队
- **killer_use_case**: 不用从零写后端，搭建可发布到多个渠道的 bot/agent
- **user_complaints**:
  - [medium/ux] 知乎用户讨论扣子工作流时，集中卡在插件、变量和节点调试等配置问题。 (https://www.zhihu.com/question/642114420)
  - [medium/ux] CSDN 问答里有用户遇到 Coze 示例中 Bot 无法触发工作流，排查点包括 Function Call 和插件授权。 (https://ask.csdn.net/questions/9336283)
  - [medium/reliability] CSDN 问答里有用户反馈扣子工作流代码节点 code timeout，说明长流程和代码节点稳定性需要额外调试。 (https://ask.csdn.net/questions/9293940)
- **unique_design_choice**: 把 Agent builder 和发布渠道绑定，强调插件与工作流的低代码组合。
- **what_it_doesnt_do**: 不暴露底层 agent 运行时的完整控制权。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.coze.cn
  - https://www.coze.cn/open/docs
  - https://www.coze.com/open/docs
  - https://www.zhihu.com/question/642114420
  - https://zhuanlan.zhihu.com/p/691215866
  - https://www.bilibili.com/video/BV1ux4y1J761/
  - https://ask.csdn.net/questions/9336283
  - https://ask.csdn.net/questions/9293940
  - https://ask.csdn.net/questions/8826348

### 020 AgentGPT

- **category**: 个人助理类
- **url**: https://github.com/reworkd/AgentGPT
- **one_liner**: 已归档的自治任务 agent
- **evidence_level**: archived
- **system_prompt_url**: https://github.com/reworkd/AgentGPT/blob/main/platform/reworkd_platform/web/api/agent/prompts.py
- **task_type**: 用户输入目标后，自动拆任务、执行、总结
- **trigger**: user_chat
- **input_modality**: text
- **output_modality**: text, action
- **tools.built_in_count**: 7
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: AgentGPT 源码 platform/reworkd_platform/web/api/agent/tools 下可见 code/conclude/image/reason/search/sidsearch/wikipedia_search 7 个具体工具文件。
- **tools.examples**: reason, search, wikipedia_search, code, conclude
- **control_flow.primary**: react_loop
- **control_flow.features**: task_creation, task_execution, loop_limit, browser_ui
- **memory**: conversation
- **model_used**: gpt-4 / unknown
- **who_uses_it**: 普通人 / 开发者
- **killer_use_case**: 体验早期 AutoGPT 式目标驱动自治 agent
- **user_complaints**:
  - [high/reliability] This agent has maxed out on loops，早期自治循环容易空转。 (https://github.com/reworkd/AgentGPT/issues/312)
  - [medium/ux] Error loading tools，工具加载和环境配置会直接阻塞任务执行。 (https://github.com/reworkd/AgentGPT/issues/629)
- **unique_design_choice**: 把 AutoGPT 式目标循环做成浏览器产品，让非开发者也能试用。
- **what_it_doesnt_do**: 没有发展成稳定维护的生产级个人助理。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/reworkd/AgentGPT
  - https://github.com/reworkd/AgentGPT/blob/main/next/posts/Understanding-AgentGPT.mdx
  - https://github.com/reworkd/AgentGPT/blob/main/platform/reworkd_platform/web/api/agent/prompts.py
  - https://www.producthunt.com/products/agentgpt
  - https://news.ycombinator.com/item?id=36079382
  - https://github.com/reworkd/AgentGPT/issues/312

### 021 Harvey

- **category**: 垂直行业类
- **url**: https://www.harvey.ai
- **one_liner**: 法律工作 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为律师做法律研究、文档分析、合同起草和知识库问答
- **trigger**: user_chat
- **input_modality**: text, file, legal_document, knowledge_base
- **output_modality**: text, document, citations, draft
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Harvey 公开平台资料披露 Assistant、Vault、Workflows 和 connectors，但不公开底层工具清单。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: document_review, legal_research, vault_search, workflow, drafting
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, document_analysis, domain_guardrails, hitl
- **memory**: vector_db + document_store + conversation
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 律师 / 法务团队
- **killer_use_case**: 围绕案卷和合同材料做法律研究与初稿
- **user_complaints**:
  - [high/safety] HN 法律科技讨论集中担心法律 AI 的幻觉、责任归属和律师复核成本。 (https://news.ycombinator.com/item?id=46155092)
  - [medium/cost] 用户社区对法律 AI 的主要顾虑是价格高、只能作为辅助，不能直接替代律师判断。 (https://news.ycombinator.com/item?id=47524570)
- **unique_design_choice**: 把通用 LLM 包装进法律文档、律所知识库和审查工作流，而不是开放式写作工具。
- **what_it_doesnt_do**: 不应在没有律师复核时给出最终法律意见。
- **confidence**: architecture=medium, complaints=low, unique_design=medium
- **sources**:
  - https://www.harvey.ai
  - https://www.harvey.ai/platform
  - https://www.harvey.ai/blog
  - https://news.ycombinator.com/item?id=46155092
  - https://news.ycombinator.com/item?id=47524570

### 022 Claygent / Clay

- **category**: 垂直行业类
- **url**: https://www.clay.com
- **one_liner**: 销售线索研究 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为销售团队自动查找线索、丰富公司/联系人信息、生成外联素材
- **trigger**: user_chat / event_driven
- **input_modality**: text, table, url, crm_data
- **output_modality**: structured_output, table, text, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Clay docs 披露 AI research、enrichment、CRM 和表格工作流，但工具数量随 provider 与集成动态变化。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: AI_research, web_enrichment, CRM_sync, email_finder, table_formula
- **control_flow.primary**: workflow
- **control_flow.features**: table_workflow, enrichment, web_research, human_review, crm_integration
- **memory**: table_state + CRM + conversation
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 销售 / 增长团队 / GTM 运营
- **killer_use_case**: 把一张公司或联系人表扩展成可外联的销售名单
- **user_complaints**:
  - [medium/cost] 用户评论常把 Clay credits 和 enrichment 成本视为主要门槛。 (https://www.g2.com/products/clay-clay/reviews)
  - [medium/ux] 用户反馈学习曲线偏陡，复杂表格和公式工作流需要反复调试。 (https://www.producthunt.com/products/clay-earth)
- **unique_design_choice**: 把 agent 放在 spreadsheet-like 表格里，每一列都可以成为研究或 enrichment 步骤。
- **what_it_doesnt_do**: 不保证所有第三方数据源都准确，也不自动替销售决定最终外联策略。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://www.clay.com
  - https://docs.clay.com
  - https://www.g2.com/products/clay-clay/reviews
  - https://www.producthunt.com/products/clay-earth

### 023 智谱 AutoGLM

- **category**: 浏览器/操作系统操作类
- **url**: https://github.com/zai-org/Open-AutoGLM
- **one_liner**: 中文 GUI 操作 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在网页或移动端 GUI 中根据自然语言完成点击、输入、查询等操作
- **trigger**: user_chat
- **input_modality**: text, screenshot, browser_state, mobile_state
- **output_modality**: action, text, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Open-AutoGLM 公开代码和 README 描述 GUI action 空间，但未整理为固定工具注册表数量。
- **tools.examples**: click, input, scroll, screenshot_parse, adb_keyboard
- **control_flow.primary**: react_loop
- **control_flow.features**: vision, gui_actions, mobile_control, browser_control
- **memory**: conversation + screen_state
- **model_used**: GLM / unknown
- **who_uses_it**: 中文开发者 / 自动化研究者
- **killer_use_case**: 让中文模型在网页或手机界面上完成开放式操作任务
- **user_complaints**:
  - [medium/reliability] 截图捕获中的 UTF-8 编码错误，中文/系统编码会影响 GUI 自动化。 (https://github.com/zai-org/Open-AutoGLM/issues/224)
  - [medium/ux] 一台主机连接多台设备时 adb keyboard 校验不通过，多设备调试容易失败。 (https://github.com/zai-org/Open-AutoGLM/issues/364)
- **unique_design_choice**: 把中文大模型能力和 GUI/手机操作动作空间结合，覆盖中文用户常见 app/网页流程。
- **what_it_doesnt_do**: 不提供面向普通用户的完整商业助理体验；更像开源研究与开发基座。
- **confidence**: architecture=medium, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/zai-org/Open-AutoGLM
  - https://github.com/zai-org/Open-AutoGLM/issues/224
  - https://github.com/zai-org/Open-AutoGLM/issues/364
  - https://www.zhipuai.cn/

### 024 ChatDev

- **category**: 多 agent 框架
- **url**: https://github.com/OpenBMB/ChatDev
- **one_liner**: 虚拟软件公司 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/OpenBMB/ChatDev/blob/main/yaml_instance/ChatDev_v1.yaml
- **task_type**: 用 CEO、CTO、程序员、测试等角色协作生成小型软件项目
- **trigger**: user_chat
- **input_modality**: text
- **output_modality**: code, file, text, report
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: ChatDev 的角色、阶段和聊天链由 CompanyConfig JSON 配置驱动，不是固定工具列表。
- **tools.examples**: ChatChain, Phase, RoleConfig, CodeReview, Test
- **control_flow.primary**: multi_agent
- **control_flow.features**: role_play, phased_workflow, chat_chain, software_company_simulation
- **memory**: conversation + file_system
- **model_used**: gpt-3.5/4 / 多模型路由
- **who_uses_it**: 研究者 / 开发者 / 学生
- **killer_use_case**: 演示多角色 agent 如何分工生成一个小软件
- **user_complaints**:
  - [medium/ux] TypeError: __init__ got unexpected keyword argument annotations，依赖版本变化会导致运行失败。 (https://github.com/OpenBMB/ChatDev/issues/493)
  - [medium/capability] HN 讨论认为演示有趣，但真实软件质量和可维护性仍需人工接管。 (https://news.ycombinator.com/item?id=37634256)
- **unique_design_choice**: 把软件开发流程明确拆成公司角色和阶段，而不是单个 agent 一口气写代码。
- **what_it_doesnt_do**: 不适合直接生成生产级复杂软件；更偏研究演示和小项目原型。
- **confidence**: architecture=high, complaints=medium, unique_design=high
- **sources**:
  - https://github.com/OpenBMB/ChatDev
  - https://arxiv.org/abs/2307.07924
  - https://github.com/OpenBMB/ChatDev/blob/main/yaml_instance/ChatDev_v1.yaml
  - https://news.ycombinator.com/item?id=37634256
  - https://github.com/OpenBMB/ChatDev/issues/493

### 025 BabyAGI

- **category**: 个人助理类
- **url**: https://github.com/yoheinakajima/babyagi
- **one_liner**: 早期自治任务循环
- **evidence_level**: legacy
- **system_prompt_url**: https://github.com/yoheinakajima/babyagi/blob/main/babyagi/functionz/packs/drafts/react_agent.py
- **task_type**: 根据一个目标持续创建、排序、执行任务
- **trigger**: user_chat
- **input_modality**: text
- **output_modality**: text, task_list
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: 早期 BabyAGI 主要是 task creation/prioritization/execution 循环，后续仓库演化为框架，未保留单一固定工具数。
- **tools.examples**: task_creation, task_prioritization, task_execution, memory_vector_store, objective_loop
- **control_flow.primary**: react_loop
- **control_flow.features**: task_queue, self_prioritization, vector_memory, autonomous_loop
- **memory**: vector_db + conversation
- **model_used**: gpt-4 / unknown
- **who_uses_it**: 开发者 / agent 研究者
- **killer_use_case**: 演示早期目标驱动自治 agent 的任务循环
- **user_complaints**:
  - [medium/capability] HN 讨论质疑 BabyAGI/AutoGPT 类循环离可靠执行真实任务还有距离。 (https://news.ycombinator.com/item?id=35581443)
  - [medium/ux] 用户 issue 仍多为概念、集成和运行问题，说明旧版自治循环没有形成稳定产品体验。 (https://github.com/yoheinakajima/babyagi/issues/400)
- **unique_design_choice**: 用极小循环把任务创建、排序、执行和记忆串起来，成为 AutoGPT 时代的基准设计。
- **what_it_doesnt_do**: 没有成为面向普通用户的长期维护商业 agent；更多作为思想原型存在。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://github.com/yoheinakajima/babyagi
  - https://github.com/yoheinakajima/babyagi/blob/main/babyagi/functionz/packs/drafts/react_agent.py
  - https://news.ycombinator.com/item?id=35581443
  - https://news.ycombinator.com/item?id=35532509
  - https://github.com/yoheinakajima/babyagi/issues/400

### 026 Adept ACT-1

- **category**: 浏览器/操作系统操作类
- **url**: https://www.adept.ai/blog/act-1
- **one_liner**: 已停止的电脑操作 agent
- **evidence_level**: legacy
- **system_prompt_url**: unknown
- **task_type**: 用模型在浏览器和桌面软件中执行用户指令
- **trigger**: user_chat
- **input_modality**: text, screenshot, browser_state
- **output_modality**: action, text
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: ACT-1 博客披露动作模型与软件界面操作，但未公开工具/API 清单；产品后来未作为独立 agent 延续。
- **tools.examples**: browser_action, software_ui_action, form_fill, spreadsheet_action, web_navigation
- **control_flow.primary**: react_loop
- **control_flow.features**: action_transformer, ui_grounding, browser_control, human_instruction
- **memory**: unknown
- **model_used**: 自研
- **who_uses_it**: 早期内测用户 / 研究者
- **killer_use_case**: 展示模型直接操作网页和软件界面的可行性
- **user_complaints**:
  - [medium/capability] HN 早期讨论质疑 demo 距离可靠处理真实复杂工作流仍有差距。 (https://news.ycombinator.com/item?id=32916732)
  - [high/other] Amazon 吸收 Adept 团队后，ACT-1 没有继续作为独立产品发展。 (https://techcrunch.com/2024/06/28/amazon-hires-founders-away-from-ai-startup-adept/)
- **unique_design_choice**: 把通用 transformer 训练成 UI action model，目标是跨网页和桌面软件执行动作。
- **what_it_doesnt_do**: 没有发展出公开可用、长期维护的独立操作系统 agent 产品。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://www.adept.ai/blog/act-1
  - https://news.ycombinator.com/item?id=32916732
  - https://news.ycombinator.com/item?id=32842860
  - https://techcrunch.com/2024/06/28/amazon-hires-founders-away-from-ai-startup-adept/
