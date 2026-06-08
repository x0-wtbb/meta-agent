# Agents DB Sample 20

Source YAML: `agents_db_sample20.yaml`

## Overview Table

| ID | Name | Category | Task Type | Control Flow | Trigger | Memory | Model | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 001 | Cursor | 编程类 | 在 IDE 中理解代码库、生成补丁、运行检查 | plan_then_execute | user_chat | conversation + file_system | 多模型路由 | primary_sources_ok |
| 002 | Claude Code | 编程类 | 在本地仓库中读写文件、运行命令、完成代码任务 | react_loop | user_chat | conversation + file_system | claude | primary_sources_ok |
| 003 | Aider | 编程类 | 在命令行里按聊天指令修改仓库文件并提交 git diff | react_loop | user_chat | conversation + file_system | 多模型路由 | primary_sources_ok |
| 004 | Cline | 编程类 | 在 VS Code 中读取项目、编辑文件、运行命令、用浏览器验证 | plan_then_execute | user_chat | conversation + file_system | 多模型路由 | primary_sources_ok |
| 005 | Browser Use | 浏览器/操作系统操作类 | 用自然语言驱动浏览器打开网页、点击、输入、提取结果 | react_loop | api_call | conversation + file_system | 多模型路由 | primary_sources_ok |
| 006 | Skyvern | 浏览器/操作系统操作类 | 在网页上执行表单填写、数据提取、下载和多步工作流 | workflow | api_call | file_system + unknown | 多模型路由 | primary_sources_ok |
| 007 | Manus | 浏览器/操作系统操作类 | 接收开放式任务后在浏览器/文件/应用环境中完成交付物 | unknown | user_chat | unknown | unknown | low_evidence |
| 008 | Intercom Fin | 客服/对话类 | 基于知识库和客户上下文回答支持问题、触发流程、升级人工 | workflow | event_driven | vector_db + conversation | 自研 / unknown | primary_sources_ok |
| 009 | Decagon | 客服/对话类 | 面向企业支持场景回答客户问题并调用后台系统处理请求 | workflow | event_driven | unknown | unknown | low_evidence |
| 010 | Lindy | 个人助理类 | 基于日历、邮箱、CRM、表单等应用触发个人和团队自动化 | workflow | scheduled / event_driven / user_chat | conversation + app_state | unknown | primary_sources_ok |
| 011 | Perplexity | 研究/搜索类 | 搜索网页、综合来源、给出带引用的答案或研究摘要 | plan_then_execute | user_chat | conversation | 多模型路由 | primary_sources_ok |
| 012 | GPT Researcher | 研究/搜索类 | 围绕研究问题搜索资料、整理来源、生成长报告 | plan_then_execute | user_chat | conversation + vector_db | 多模型路由 | primary_sources_ok |
| 013 | STORM | 研究/搜索类 | 围绕主题检索资料、模拟提问、生成带引用的长文章 | multi_agent | user_chat | vector_db | 多模型路由 | primary_sources_ok |
| 014 | Jasper Agents | 写作/内容类 | 按品牌语气和营销流程生成、改写、复用内容 | workflow | user_chat | file_system + unknown | 多模型路由 / unknown | primary_sources_ok |
| 015 | PandasAI | 数据分析类 | 把自然语言问题转成 pandas/SQL 分析、图表和解释 | react_loop | user_chat | conversation + vector_db | 多模型路由 | primary_sources_ok |
| 016 | CrewAI | 多 agent 框架 | 用 agents、tasks、crews、flows 组织多角色协作任务 | multi_agent | api_call | conversation + vector_db + file_system | 多模型路由 | primary_sources_ok |
| 017 | AutoGen | 多 agent 框架 | 用多个可工具调用的 agent 通过消息传递协同完成任务 | multi_agent | api_call | conversation + unknown | 多模型路由 | primary_sources_ok |
| 018 | Dify | 开发框架本身 | 通过 Agent、Chatflow、Workflow、知识库和插件构建 LLM 应用 | workflow | api_call / user_chat / event_driven | conversation + vector_db | 多模型路由 | primary_sources_ok |
| 019 | Coze / 扣子 | 开发框架本身 | 用工作流、插件、知识库和发布渠道搭建对话式 agent | workflow | user_chat / api_call / event_driven | conversation + vector_db | 多模型路由 / unknown | primary_sources_ok |
| 020 | AgentGPT | 个人助理类 | 用户输入目标后，自动拆任务、执行、总结 | react_loop | user_chat | conversation | gpt-4 / unknown | primary_sources_ok |

## Full Cases

### 001 Cursor

- Category: 编程类
- URL: https://cursor.com/docs
- One-liner: IDE 内代码修改 agent
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 在 IDE 中理解代码库、生成补丁、运行检查
- Trigger: user_chat
- Input modality: text, file, codebase, image
- Output modality: text, code_diff, action
- Control flow: plan_then_execute
- Tools count: 10+
- Tools examples: codebase_search, edit_file, terminal, web_search, MCP
- Memory: conversation + file_system
- Model used: 多模型路由
- Who uses it: 开发者
- Killer use case: 在现有项目里跨文件实现功能或修 bug
- User complaints: 真实抱怨集中在价格/用量不透明、Agent 偶尔改动范围过大、代码库索引或上下文遗漏。
- Unique design choice: 把聊天、代码索引、规则、MCP 和编辑器 diff 合在同一个 IDE 工作面里。
- What it doesn't do: 不把主要体验设计成无人值守的云端任务队列。
- Sources:
  - https://cursor.com/docs
  - https://cursor.com/docs/rules
  - https://www.producthunt.com/products/cursor
  - https://forum.cursor.com/

### 002 Claude Code

- Category: 编程类
- URL: https://code.claude.com/docs/en/overview
- One-liner: 终端里的代码 agent
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 在本地仓库中读写文件、运行命令、完成代码任务
- Trigger: user_chat
- Input modality: text, file, codebase
- Output modality: text, code_diff, action
- Control flow: react_loop
- Tools count: 10+
- Tools examples: read_file, edit_file, bash, grep, MCP
- Memory: conversation + file_system
- Model used: claude
- Who uses it: 开发者
- Killer use case: 让 Claude 在终端里完成多步代码修改并运行验证命令
- User complaints: 常见抱怨是 token/订阅成本高、长任务需要人工盯着、权限确认和工具调用有摩擦。
- Unique design choice: 用 CLAUDE.md 和本地开发工具链把项目约定显式写进 agent 环境。
- What it doesn't do: 默认不绕过本地权限直接执行高风险操作。
- Sources:
  - https://code.claude.com/docs/en/overview
  - https://docs.anthropic.com/en/docs/claude-code/memory
  - https://www.anthropic.com/engineering/claude-code-best-practices

### 003 Aider

- Category: 编程类
- URL: https://github.com/Aider-AI/aider
- One-liner: Git 友好的结对编程 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/Aider-AI/aider/blob/main/aider/coders/base_prompts.py
- Task type: 在命令行里按聊天指令修改仓库文件并提交 git diff
- Trigger: user_chat
- Input modality: text, file, codebase, voice
- Output modality: text, code_diff, git_commit
- Control flow: react_loop
- Tools count: 6-8
- Tools examples: repo_map, edit_file, git_diff, run_tests, lint_command
- Memory: conversation + file_system
- Model used: 多模型路由
- Who uses it: 开发者
- Killer use case: 在终端里让模型直接改文件并用 git 追踪每步变化
- User complaints: 常见问题包括大仓库上下文选择困难、API 成本高、复杂补丁偶尔应用失败。
- Unique design choice: 把 repo map 作为代码库压缩表示，让 CLI agent 在有限上下文里定位文件。
- What it doesn't do: 不提供完整 IDE UI，也不主打浏览器或云端自动化。
- Sources:
  - https://github.com/Aider-AI/aider
  - https://aider.chat/docs/
  - https://github.com/Aider-AI/aider/issues

### 004 Cline

- Category: 编程类
- URL: https://github.com/cline/cline
- One-liner: VS Code 开源编码 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/cline/cline/tree/main/apps/vscode/src/core/prompts/system-prompt
- Task type: 在 VS Code 中读取项目、编辑文件、运行命令、用浏览器验证
- Trigger: user_chat
- Input modality: text, file, codebase, screenshot
- Output modality: text, code_diff, action
- Control flow: plan_then_execute
- Tools count: 20+
- Tools examples: read_file, replace_in_file, execute_command, browser_action, use_mcp_tool
- Memory: conversation + file_system
- Model used: 多模型路由
- Who uses it: 开发者
- Killer use case: 在编辑器里让 agent 计划、修改、运行、验证一个开发任务
- User complaints: 常见抱怨是模型调用成本高、自动批准模式有风险、工具/模型配置复杂。
- Unique design choice: 显式区分 Plan 与 Act，并把工具、MCP、规则、Memory Bank 放进开源 prompt 体系。
- What it doesn't do: 默认不无提示地执行所有工具调用，强调用户批准。
- Sources:
  - https://github.com/cline/cline
  - https://docs.cline.bot/cline-overview
  - https://docs.cline.bot/core-workflows/plan-and-act
  - https://docs.cline.bot/tools-reference/all-cline-tools

### 005 Browser Use

- Category: 浏览器/操作系统操作类
- URL: https://github.com/browser-use/browser-use
- One-liner: 网页操作自动化 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/browser-use/browser-use/blob/main/browser_use/agent/system_prompts/system_prompt.md
- Task type: 用自然语言驱动浏览器打开网页、点击、输入、提取结果
- Trigger: api_call
- Input modality: text, file, browser_state, screenshot
- Output modality: action, text, structured_output, file
- Control flow: react_loop
- Tools count: 10+
- Tools examples: navigate, click, type, extract_content, download_file
- Memory: conversation + file_system
- Model used: 多模型路由
- Who uses it: 开发者 / 自动化工程师
- Killer use case: 把网页流程包装成可调用的自动化任务
- User complaints: 用户常抱怨登录、验证码、页面变化和长流程稳定性；云端版本还会涉及成本和延迟。
- Unique design choice: 把浏览器状态转成 agent 可操作的结构化动作空间，并提供云端浏览器会话。
- What it doesn't do: 不保证任意网站都能绕过反自动化、验证码或登录限制。
- Sources:
  - https://github.com/browser-use/browser-use
  - https://docs.browser-use.com/cloud/agent/quickstart
  - https://docs.browser-use.com/cloud/agent/human-in-the-loop
  - https://news.ycombinator.com/item?id=43173378

### 006 Skyvern

- Category: 浏览器/操作系统操作类
- URL: https://github.com/Skyvern-AI/skyvern
- One-liner: 视觉网页流程 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/Skyvern-AI/skyvern/blob/main/skyvern/forge/prompts.py
- Task type: 在网页上执行表单填写、数据提取、下载和多步工作流
- Trigger: api_call
- Input modality: text, screenshot, browser_state, file
- Output modality: action, structured_output, file
- Control flow: workflow
- Tools count: 10+
- Tools examples: browser_action, vision_observer, workflow_blocks, data_extraction, webhook
- Memory: file_system + unknown
- Model used: 多模型路由
- Who uses it: 开发者 / 运营自动化团队
- Killer use case: 自动完成没有稳定 API 的网页后台流程
- User complaints: 常见问题是自托管安装复杂、登录/验证码流程脆弱、长任务慢或需要人工接管。
- Unique design choice: 少依赖 CSS selector，更多依赖截图/视觉状态和工作流节点。
- What it doesn't do: 不把网页自动化简化成固定 selector 脚本生成器。
- Sources:
  - https://github.com/Skyvern-AI/skyvern
  - https://docs.skyvern.com/
  - https://news.ycombinator.com/item?id=41936745

### 007 Manus

- Category: 浏览器/操作系统操作类
- URL: https://manus.im
- One-liner: 通用任务执行 agent
- Evidence level: low_evidence
- System prompt URL: unknown
- Task type: 接收开放式任务后在浏览器/文件/应用环境中完成交付物
- Trigger: user_chat
- Input modality: text, file
- Output modality: text, file, action
- Control flow: unknown
- Tools count: unknown
- Tools examples: browser, file_system, web_search, code_execution
- Memory: unknown
- Model used: unknown
- Who uses it: 普通人 / 知识工作者
- Killer use case: 把研究、网页操作、文件整理合成一个可交付任务
- User complaints: 公开讨论里的常见抱怨包括等待名单/可用性、长任务稳定性、结果需要复核。
- Unique design choice: 公开定位更接近通用工作代理，而不是单一浏览器或单一写作工具。
- What it doesn't do: 公开资料没有足够细节说明其底层模型、工具清单和记忆机制。
- Sources:
  - https://manus.im
  - https://docs.manus.im/
  - https://hn.algolia.com/?q=Manus%20AI

### 008 Intercom Fin

- Category: 客服/对话类
- URL: https://fin.ai
- One-liner: 客服问答与升级 agent
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 基于知识库和客户上下文回答支持问题、触发流程、升级人工
- Trigger: event_driven
- Input modality: text, conversation, knowledge_base
- Output modality: text, handoff, action
- Control flow: workflow
- Tools count: unknown
- Tools examples: knowledge_sources, data_connectors, procedures, workflow_handoff, reporting
- Memory: vector_db + conversation
- Model used: 自研 / unknown
- Who uses it: 客服团队 / 客户支持负责人
- Killer use case: 用现有帮助文档自动处理一线客服问题
- User complaints: 真实抱怨集中在知识必须整理干净、跨系统资料同步麻烦、升级人工规则需要精调。
- Unique design choice: 把知识源、流程、升级规则和 outcome 计费放在客服系统内部。
- What it doesn't do: 不适合在缺少可靠支持内容时直接承担高风险决策。
- Sources:
  - https://fin.ai
  - https://www.intercom.com/help/en/collections/6485365-fin-ai-agent
  - https://www.intercom.com/help/en/articles/9440354-knowledge-sources-to-power-ai-agents-and-self-serve-support
  - https://www.intercom.com/help/en/articles/9569407-fin-ai-agent-actions-beta
  - https://www.reddit.com/r/SaaS/comments/1isn427/pros_and_cons_of_intercom_ai_agent/

### 009 Decagon

- Category: 客服/对话类
- URL: https://decagon.ai
- One-liner: 企业客服自动化 agent
- Evidence level: low_evidence
- System prompt URL: unknown
- Task type: 面向企业支持场景回答客户问题并调用后台系统处理请求
- Trigger: event_driven
- Input modality: text, conversation, knowledge_base
- Output modality: text, handoff, action
- Control flow: workflow
- Tools count: unknown
- Tools examples: help_center_search, CRM, ticketing_system, custom_actions
- Memory: unknown
- Model used: unknown
- Who uses it: 客服团队 / 企业运营团队
- Killer use case: 处理高频客服请求并把复杂请求转给人工或系统流程
- User complaints: unknown
- Unique design choice: 公开资料强调企业级定制和系统集成，而不是自助式 bot builder。
- What it doesn't do: 公开资料不足以验证 prompt、工具清单、长期记忆和失败恢复设计。
- Sources:
  - https://decagon.ai
  - https://a16z.com/announcement/investing-in-decagon/

### 010 Lindy

- Category: 个人助理类
- URL: https://www.lindy.ai
- One-liner: 跨应用个人助理 agent
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 基于日历、邮箱、CRM、表单等应用触发个人和团队自动化
- Trigger: scheduled / event_driven / user_chat
- Input modality: text, email, calendar_event, file, form
- Output modality: text, action, task, calendar_event
- Control flow: workflow
- Tools count: 100+
- Tools examples: Gmail, Google Calendar, Slack, HubSpot, webhook
- Memory: conversation + app_state
- Model used: unknown
- Who uses it: 创始人 / 销售 / 运营 / 普通知识工作者
- Killer use case: 把邮件、会议、CRM 更新和提醒串成自动化助理
- User complaints: 常见抱怨是初始配置成本、集成可靠性、需要为高风险动作设置人工确认。
- Unique design choice: 把 agent 包装成可触发的 Lindy，而不是只在聊天框里被动回答。
- What it doesn't do: 不把所有能力暴露成开发者框架；更偏产品化工作流。
- Sources:
  - https://www.lindy.ai
  - https://docs.lindy.ai
  - https://www.producthunt.com/products/lindy

### 011 Perplexity

- Category: 研究/搜索类
- URL: https://www.perplexity.ai
- One-liner: 带引用的搜索问答 agent
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 搜索网页、综合来源、给出带引用的答案或研究摘要
- Trigger: user_chat
- Input modality: text, file
- Output modality: text, citations
- Control flow: plan_then_execute
- Tools count: unknown
- Tools examples: web_search, source_retrieval, citation, file_analysis
- Memory: conversation
- Model used: 多模型路由
- Who uses it: 普通人 / 研究者 / 产品经理
- Killer use case: 快速查资料并获得可点击来源
- User complaints: 常见抱怨是引用不一定支撑结论、来源质量波动、复杂研究仍需人工复核。
- Unique design choice: 把搜索结果、答案和引用作为核心交互，而不是把网页搜索藏成后台工具。
- What it doesn't do: 不保证引用等同于事实核验，也不替代专业审稿。
- Sources:
  - https://www.perplexity.ai
  - https://www.perplexity.ai/hub/faq
  - https://www.producthunt.com/products/perplexity-ai

### 012 GPT Researcher

- Category: 研究/搜索类
- URL: https://github.com/assafelovic/gpt-researcher
- One-liner: 开源深度研究 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/assafelovic/gpt-researcher/blob/main/gpt_researcher/prompts.py
- Task type: 围绕研究问题搜索资料、整理来源、生成长报告
- Trigger: user_chat
- Input modality: text, url, file
- Output modality: text, report, citations, file
- Control flow: plan_then_execute
- Tools count: 10+
- Tools examples: web_search, scraper, retriever, writer, citation_manager
- Memory: conversation + vector_db
- Model used: 多模型路由
- Who uses it: 研究者 / 开发者 / 分析师
- Killer use case: 用开源代码生成带来源的研究报告
- User complaints: 常见问题是搜索质量依赖外部 API、报告会混入弱来源、长任务成本和延迟高。
- Unique design choice: 把研究拆成 planner/researcher/writer/editor 等角色，也支持多 agent 版本。
- What it doesn't do: 不保证所有来源权威，也不替代人工事实核查。
- Sources:
  - https://github.com/assafelovic/gpt-researcher
  - https://docs.gptr.dev/
  - https://github.com/assafelovic/gpt-researcher/issues

### 013 STORM

- Category: 研究/搜索类
- URL: https://github.com/stanford-oval/storm
- One-liner: 维基式文章研究 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/stanford-oval/storm/blob/main/knowledge_storm/collaborative_storm/modules/co_storm_agents.py
- Task type: 围绕主题检索资料、模拟提问、生成带引用的长文章
- Trigger: user_chat
- Input modality: text
- Output modality: text, article, citations
- Control flow: multi_agent
- Tools count: 4-6
- Tools examples: retriever, question_asker, outline_generator, article_writer, citation_manager
- Memory: vector_db
- Model used: 多模型路由
- Who uses it: 研究者 / 学生 / 内容团队
- Killer use case: 从零生成结构化、可追溯来源的主题综述
- User complaints: 常见问题是安装和 API key 配置复杂、引用质量依赖检索源、生成文章仍需编辑。
- Unique design choice: 用多个视角的提问者模拟资料采访，再汇总为文章大纲和正文。
- What it doesn't do: 不面向实时网页操作或企业工作流自动化。
- Sources:
  - https://github.com/stanford-oval/storm
  - https://arxiv.org/abs/2402.14207
  - https://github.com/stanford-oval/storm/issues

### 014 Jasper Agents

- Category: 写作/内容类
- URL: https://www.jasper.ai/agents
- One-liner: 营销内容工作流 agent
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 按品牌语气和营销流程生成、改写、复用内容
- Trigger: user_chat
- Input modality: text, brand_assets, file
- Output modality: text, file
- Control flow: workflow
- Tools count: unknown
- Tools examples: brand_voice, knowledge_base, campaign_workflow, template, review
- Memory: file_system + unknown
- Model used: 多模型路由 / unknown
- Who uses it: 市场团队 / 内容团队
- Killer use case: 把品牌资料转成可发布的营销文案和 campaign 资产
- User complaints: 常见抱怨是输出同质化、品牌语气需要持续调校、价格对小团队偏高。
- Unique design choice: 围绕品牌知识和营销流程约束生成，而不是开放式通用聊天。
- What it doesn't do: 不主打代码执行、浏览器操作或复杂外部系统自动化。
- Sources:
  - https://www.jasper.ai/agents
  - https://help.jasper.ai
  - https://www.producthunt.com/products/jasper

### 015 PandasAI

- Category: 数据分析类
- URL: https://github.com/sinaptik-ai/pandas-ai
- One-liner: 数据表聊天分析 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/sinaptik-ai/pandas-ai/blob/main/pandasai/core/prompts/generate_system_message.py
- Task type: 把自然语言问题转成 pandas/SQL 分析、图表和解释
- Trigger: user_chat
- Input modality: text, csv, dataframe, database
- Output modality: text, chart, code, file
- Control flow: react_loop
- Tools count: 6-8
- Tools examples: python_executor, SQL_query, chart_generator, dataframe_schema, vector_db_docs
- Memory: conversation + vector_db
- Model used: 多模型路由
- Who uses it: 数据分析师 / 开发者 / 业务人员
- Killer use case: 直接问数据表问题并生成分析代码或图表
- User complaints: 常见问题是生成代码需要沙箱约束、复杂表结构容易误解、依赖环境和数据权限配置。
- Unique design choice: 让 LLM 生成可执行分析代码，并用错误修正 prompt 处理执行失败。
- What it doesn't do: 不承诺替代数据建模、权限治理或人工统计判断。
- Sources:
  - https://github.com/sinaptik-ai/pandas-ai
  - https://docs.pandas-ai.com/v3/agent
  - https://github.com/sinaptik-ai/pandas-ai/issues

### 016 CrewAI

- Category: 多 agent 框架
- URL: https://github.com/crewAIInc/crewAI
- One-liner: 角色化多 agent 框架
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/crewAIInc/crewAI/blob/main/lib/cli/src/crewai_cli/templates/crew/config/agents.yaml
- Task type: 用 agents、tasks、crews、flows 组织多角色协作任务
- Trigger: api_call
- Input modality: text, file, api_event
- Output modality: text, file, action, structured_output
- Control flow: multi_agent
- Tools count: many
- Tools examples: agent, task, crew, flow, tool_plugin
- Memory: conversation + vector_db + file_system
- Model used: 多模型路由
- Who uses it: 开发者 / 自动化团队
- Killer use case: 把业务流程拆成多个角色和任务链执行
- User complaints: 常见抱怨是抽象较多、调试复杂、任务边界设计不好时输出不稳定。
- Unique design choice: 强制把角色、目标、任务和流程显式建模，降低随手写 prompt 的自由度。
- What it doesn't do: 不是单一开箱产品，用户仍要设计流程和工具。
- Sources:
  - https://github.com/crewAIInc/crewAI
  - https://docs.crewai.com/concepts/agents
  - https://docs.crewai.com/concepts/crews
  - https://github.com/crewAIInc/crewAI/issues

### 017 AutoGen

- Category: 多 agent 框架
- URL: https://github.com/microsoft/autogen
- One-liner: 微软多 agent 对话框架
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 用多个可工具调用的 agent 通过消息传递协同完成任务
- Trigger: api_call
- Input modality: text, file, api_event
- Output modality: text, code, action, structured_output
- Control flow: multi_agent
- Tools count: many
- Tools examples: AssistantAgent, UserProxyAgent, GroupChat, code_executor, tool_call
- Memory: conversation + unknown
- Model used: 多模型路由
- Who uses it: 开发者 / 研究者
- Killer use case: 快速实验多 agent 对话、代码执行和工具调用模式
- User complaints: 常见抱怨是版本/API 迁移成本、概念多、生产化需要额外编排和观测。
- Unique design choice: 把 agent 协作建模为可编程消息协议和 group chat。
- What it doesn't do: 不直接提供一个面向最终用户的完整应用。
- Sources:
  - https://github.com/microsoft/autogen
  - https://microsoft.github.io/autogen/
  - https://github.com/microsoft/autogen/issues

### 018 Dify

- Category: 开发框架本身
- URL: https://github.com/langgenius/dify
- One-liner: 开源 LLM 应用平台
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/langgenius/dify/blob/main/api/core/agent/prompt/template.py
- Task type: 通过 Agent、Chatflow、Workflow、知识库和插件构建 LLM 应用
- Trigger: api_call / user_chat / event_driven
- Input modality: text, file, image, audio, api_event
- Output modality: text, action, file, structured_output
- Control flow: workflow
- Tools count: many
- Tools examples: workflow_node, knowledge_base, tool_plugin, model_provider, conversation_variables
- Memory: conversation + vector_db
- Model used: 多模型路由
- Who uses it: 开发者 / 产品经理 / 企业内部工具团队
- Killer use case: 低代码搭建带知识库和工具调用的企业 AI 应用
- User complaints: 常见抱怨是自托管和插件生态配置复杂、版本升级易踩坑、复杂工作流调试成本高。
- Unique design choice: 把 Agent、RAG、Workflow、插件、API 发布合成一个可视化应用平台。
- What it doesn't do: 不替用户自动决定业务流程；流程图和工具仍需人工设计。
- Sources:
  - https://github.com/langgenius/dify
  - https://docs.dify.ai/en/use-dify/getting-started/introduction
  - https://docs.dify.ai/en/develop-plugin/dev-guides-and-walkthroughs/agent-strategy-plugin
  - https://github.com/langgenius/dify/issues

### 019 Coze / 扣子

- Category: 开发框架本身
- URL: https://www.coze.cn
- One-liner: 字节系 agent 搭建平台
- Evidence level: primary_sources_ok
- System prompt URL: unknown
- Task type: 用工作流、插件、知识库和发布渠道搭建对话式 agent
- Trigger: user_chat / api_call / event_driven
- Input modality: text, file, image, voice
- Output modality: text, action, structured_output
- Control flow: workflow
- Tools count: many
- Tools examples: workflow, plugin, knowledge_base, database, publish_channel
- Memory: conversation + vector_db
- Model used: 多模型路由 / unknown
- Who uses it: 开发者 / 运营 / 内容团队
- Killer use case: 不用从零写后端，搭建可发布到多个渠道的 bot/agent
- User complaints: 中文社区常见抱怨是平台抽象较重、插件/工作流调试麻烦、不同地区版本能力不一致。
- Unique design choice: 把 Agent builder 和发布渠道绑定，强调插件与工作流的低代码组合。
- What it doesn't do: 不暴露底层 agent 运行时的完整控制权。
- Sources:
  - https://www.coze.cn
  - https://www.coze.cn/open/docs
  - https://www.coze.com/open/docs

### 020 AgentGPT

- Category: 个人助理类
- URL: https://github.com/reworkd/AgentGPT
- One-liner: 已归档的自治任务 agent
- Evidence level: primary_sources_ok
- System prompt URL: https://github.com/reworkd/AgentGPT/blob/main/platform/reworkd_platform/web/api/agent/prompts.py
- Task type: 用户输入目标后，自动拆任务、执行、总结
- Trigger: user_chat
- Input modality: text
- Output modality: text, action
- Control flow: react_loop
- Tools count: 5-8
- Tools examples: task_creation, task_execution, web_search, summarize, tool_call
- Memory: conversation
- Model used: gpt-4 / unknown
- Who uses it: 普通人 / 开发者
- Killer use case: 体验早期 AutoGPT 式目标驱动自治 agent
- User complaints: 典型问题是容易空转、目标拆解质量不稳定、真实工具能力弱；仓库目前已归档。
- Unique design choice: 把 AutoGPT 式目标循环做成浏览器产品，让非开发者也能试用。
- What it doesn't do: 没有发展成稳定维护的生产级个人助理。
- Sources:
  - https://github.com/reworkd/AgentGPT
  - https://github.com/reworkd/AgentGPT/blob/main/next/posts/Understanding-AgentGPT.mdx
  - https://www.producthunt.com/products/agentgpt
