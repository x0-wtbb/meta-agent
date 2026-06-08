# Agents DB Full 100

生成时间：2026-05-31 20:25:01 +0800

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
| 051 | Elicit | 研究/搜索类 | primary_sources_ok | workflow | -1 | 0 | conversation + paper_collection | medium | medium | [link](https://elicit.com) |
| 052 | Consensus | 研究/搜索类 | primary_sources_ok | plan_then_execute | -1 | 0 | conversation | low | low | [link](https://consensus.app) |
| 053 | You.com | 研究/搜索类 | primary_sources_ok | plan_then_execute | -1 | 0 | conversation | low | low | [link](https://you.com) |
| 054 | HyperWrite | 写作/内容类 | primary_sources_ok | hybrid | -1 | 0 | document_context + conversation | low | medium | [link](https://www.hyperwriteai.com) |
| 055 | Copy.ai GTM AI | 写作/内容类 | primary_sources_ok | workflow | -1 | 0 | brand_knowledge + workflow_state | medium | medium | [link](https://www.copy.ai) |
| 056 | Anyword | 写作/内容类 | primary_sources_ok | workflow | -1 | 0 | brand_knowledge + campaign_context | low | medium | [link](https://www.anyword.com) |
| 057 | Hex Magic AI | 数据分析类 | primary_sources_ok | workflow | -1 | 0 | notebook_context + database_schema | medium | medium | [link](https://hex.tech/product/magic-ai/) |
| 058 | Vanna | 数据分析类 | primary_sources_ok | workflow | -1 | 0 | vector_db + database_schema | high | high | [link](https://github.com/vanna-ai/vanna) |
| 059 | Defog.ai | 数据分析类 | primary_sources_ok | workflow | -1 | 0 | database_schema + metadata + unknown | medium | medium | [link](https://defog.ai) |
| 060 | Outerbase EZQL | 数据分析类 | primary_sources_ok | workflow | -1 | 0 | database_schema + workspace_state | low | low | [link](https://www.outerbase.com) |
| 061 | OpenAI Swarm | 多 agent 框架 | archived | multi_agent | 0 | 0 | conversation | high | medium | [link](https://github.com/openai/swarm) |
| 062 | MetaGPT | 多 agent 框架 | primary_sources_ok | multi_agent | -1 | 0 | conversation + file_system + role_memory | high | high | [link](https://github.com/FoundationAgents/MetaGPT) |
| 063 | CAMEL-AI | 多 agent 框架 | primary_sources_ok | multi_agent | -1 | 0 | conversation + vector_db + user_defined | high | high | [link](https://github.com/camel-ai/camel) |
| 064 | Agno | 多 agent 框架 | primary_sources_ok | hybrid | -1 | 0 | conversation + vector_db + user_defined | high | high | [link](https://github.com/agno-agi/agno) |
| 065 | Spellbook | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | document_context + conversation | medium | medium | [link](https://www.spellbook.legal) |
| 066 | Hippocratic AI | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | patient_context + conversation | medium | low | [link](https://www.hippocraticai.com) |
| 067 | Glass Health | 垂直行业类 | primary_sources_ok | plan_then_execute | -1 | 0 | conversation + clinical_context | low | low | [link](https://glass.health) |
| 068 | 11x.ai Alice | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | CRM + lead_history + conversation | low | low | [link](https://www.11x.ai) |
| 069 | Artisan Ava | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | CRM + lead_history + campaign_state | low | low | [link](https://www.artisan.co) |
| 070 | Mercor | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | candidate_profile + job_context | low | medium | [link](https://mercor.com) |
| 071 | Paradox Olivia | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | candidate_profile + conversation + ATS | medium | medium | [link](https://www.paradox.ai) |
| 072 | Numeric AI | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | ERP + close_history + task_state | medium | medium | [link](https://www.numeric.io) |
| 073 | Pry Financial | 垂直行业类 | legacy | workflow | -1 | 0 | financial_model + accounting_data | low | medium | [link](https://www.pry.co) |
| 074 | EliseAI | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | property_context + lead_history + conversation | medium | medium | [link](https://www.eliseai.com) |
| 075 | Structurely | 垂直行业类 | primary_sources_ok | workflow | -1 | 0 | lead_history + CRM + conversation | low | medium | [link](https://www.structurely.com) |
| 076 | LaVague | 浏览器/操作系统操作类 | primary_sources_ok | react_loop | -1 | 0 | conversation + browser_state | medium | high | [link](https://github.com/lavague-ai/LaVague) |
| 077 | Cresta AI Agent | 客服/对话类 | primary_sources_ok | workflow | -1 | 0 | conversation + customer_context + knowledge_base | medium | medium | [link](https://cresta.com) |
| 078 | Kustomer AI Agents | 客服/对话类 | primary_sources_ok | workflow | -1 | 0 | customer_profile + conversation + ticket_history | medium | medium | [link](https://www.kustomer.com) |
| 079 | Humane AI Pin | 个人助理类 | legacy | hybrid | -1 | 0 | unknown | low | high | [link](https://humane.com) |
| 080 | Character.AI | 游戏/创意类 | primary_sources_ok | react_loop | -1 | 0 | conversation + character_profile + unknown | low | high | [link](https://character.ai) |
| 081 | Replika | 游戏/创意类 | primary_sources_ok | react_loop | -1 | 0 | long_term_profile + conversation | low | high | [link](https://replika.com) |
| 082 | AI Dungeon | 游戏/创意类 | primary_sources_ok | react_loop | -1 | 0 | story_memory + conversation | medium | high | [link](https://aidungeon.com) |
| 083 | Inworld AI | 游戏/创意类 | primary_sources_ok | react_loop | -1 | 0 | character_memory + game_state | medium | low | [link](https://www.inworld.ai) |
| 084 | Convai | 游戏/创意类 | primary_sources_ok | react_loop | -1 | 0 | character_context + game_state | medium | low | [link](https://www.convai.com) |
| 085 | Suno | 游戏/创意类 | primary_sources_ok | workflow | -1 | 0 | conversation + project_state | low | medium | [link](https://suno.com) |
| 086 | LlamaIndex | 开发框架本身 | primary_sources_ok | hybrid | -1 | 0 | vector_db + user_defined | high | high | [link](https://github.com/run-llama/llama_index) |
| 087 | Haystack | 开发框架本身 | primary_sources_ok | workflow | -1 | 0 | document_store + user_defined | high | high | [link](https://github.com/deepset-ai/haystack) |
| 088 | Semantic Kernel | 开发框架本身 | primary_sources_ok | hybrid | -1 | 0 | user_defined + vector_db | high | high | [link](https://github.com/microsoft/semantic-kernel) |
| 089 | PydanticAI | 开发框架本身 | primary_sources_ok | react_loop | 0 | 0 | conversation + user_defined | high | high | [link](https://github.com/pydantic/pydantic-ai) |
| 090 | Mastra | 开发框架本身 | primary_sources_ok | hybrid | -1 | 0 | conversation + vector_db + user_defined | high | high | [link](https://github.com/mastra-ai/mastra) |
| 091 | Qwen-Agent | 开发框架本身 | primary_sources_ok | react_loop | -1 | 0 | conversation + vector_db + user_defined | high | high | [link](https://github.com/QwenLM/Qwen-Agent) |
| 092 | XAgent | 多 agent 框架 | primary_sources_ok | plan_then_execute | -1 | 0 | conversation + file_system + unknown | medium | high | [link](https://github.com/OpenBMB/XAgent) |
| 093 | AgentScope | 多 agent 框架 | primary_sources_ok | multi_agent | -1 | 0 | conversation + short_term_memory + user_defined | high | high | [link](https://github.com/agentscope-ai/agentscope) |
| 094 | DB-GPT | 数据分析类 | primary_sources_ok | workflow | -1 | 0 | database_schema + vector_db + conversation | high | high | [link](https://github.com/eosphoros-ai/DB-GPT) |
| 095 | Langchain-Chatchat | 开发框架本身 | primary_sources_ok | workflow | -1 | 0 | vector_db + conversation | high | high | [link](https://github.com/chatchat-space/Langchain-Chatchat) |
| 096 | AutoGPT Classic | 个人助理类 | legacy | react_loop | -1 | 0 | vector_db + conversation + file_system | medium | high | [link](https://github.com/Significant-Gravitas/AutoGPT) |
| 097 | SuperAGI | 开发框架本身 | legacy | react_loop | -1 | 0 | vector_db + conversation + file_system | medium | high | [link](https://github.com/TransformerOptimus/SuperAGI) |
| 098 | Continue | 编程类 | primary_sources_ok | hybrid | -1 | 0 | conversation + codebase_context | high | high | [link](https://github.com/continuedev/continue) |
| 099 | v0 | 编程类 | leaked | hybrid | 10 | 0 | conversation + project_context | medium | medium | [link](https://v0.dev) |
| 100 | MultiOn Agent Q | 浏览器/操作系统操作类 | primary_sources_ok | hybrid | -1 | 0 | conversation + browser_state | low | medium | [link](https://www.multion.ai) |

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

### 051 Elicit

- **category**: 研究/搜索类
- **url**: https://elicit.com
- **one_liner**: 论文综述研究 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 围绕研究问题检索论文、提取字段、生成文献综述表
- **trigger**: user_chat
- **input_modality**: text, paper, pdf
- **output_modality**: text, table, citations, summary
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Elicit 公开帮助文档描述 paper search、extract data、summarize、concepts 等能力，但未公开工具注册表数量。
- **tools.examples**: paper_search, data_extraction, summarize_abstract, concept_search, citation
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, structured_extraction, paper_table, citation
- **memory**: conversation + paper_collection
- **model_used**: unknown
- **who_uses_it**: 研究者 / 学生 / 分析师
- **killer_use_case**: 把一批论文整理成可比较的 evidence table
- **user_complaints**:
  - [medium/reliability] G2 用户反馈 Elicit 能找论文，但结果仍会漏文献或需要人工检查相关性。 (https://www.g2.com/products/elicit/reviews)
  - [medium/cost] Product Hunt 用户评论提到免费额度和高级功能限制会影响深度研究工作流。 (https://www.producthunt.com/products/elicit)
- **unique_design_choice**: 把输出重点放在论文字段抽取和表格比较，而不是聊天式摘要。
- **what_it_doesnt_do**: 不替代系统综述的检索策略、纳排标准和人工质量评价。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://elicit.com
  - https://support.elicit.com
  - https://www.g2.com/products/elicit/reviews
  - https://www.producthunt.com/products/elicit

### 052 Consensus

- **category**: 研究/搜索类
- **url**: https://consensus.app
- **one_liner**: 科学证据问答 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 检索科学论文并用证据回答研究/健康/政策问题
- **trigger**: user_chat
- **input_modality**: text
- **output_modality**: text, citations, paper_list
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Consensus 公开资料披露学术搜索、Consensus Meter、引用和摘要能力，未公开工具数量。
- **tools.examples**: paper_search, consensus_meter, citation, summarize, filter_study_type
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: retrieval, evidence_synthesis, citation, source_filtering
- **memory**: conversation
- **model_used**: unknown
- **who_uses_it**: 研究者 / 学生 / 医疗健康读者
- **killer_use_case**: 用论文证据快速回答一个科学问题
- **user_complaints**:
  - [medium/reliability] Product Hunt 用户反馈 Consensus 的答案仍要打开论文核查，不能只看 AI 摘要。 (https://www.producthunt.com/products/consensus)
  - [medium/capability] G2 用户反馈检索覆盖和过滤条件会影响答案质量，细分领域不一定够全。 (https://www.g2.com/products/consensus/reviews)
- **unique_design_choice**: 用 Consensus Meter 试图把论文结论分布显式展示给用户。
- **what_it_doesnt_do**: 不替用户做医学诊断或专业决策。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://consensus.app
  - https://help.consensus.app
  - https://www.producthunt.com/products/consensus
  - https://www.g2.com/products/consensus/reviews

### 053 You.com

- **category**: 研究/搜索类
- **url**: https://you.com
- **one_liner**: 搜索与研究聊天 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 搜索网页、读取来源并用聊天方式回答和生成研究结果
- **trigger**: user_chat
- **input_modality**: text, file
- **output_modality**: text, citations, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: You.com 公开产品资料描述搜索、研究、写作和编码模式，但未公开低层工具数量。
- **tools.examples**: web_search, source_reader, citation, research_mode, file_analysis
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: retrieval, citations, mode_selection, answer_synthesis
- **memory**: conversation
- **model_used**: 多模型路由
- **who_uses_it**: 普通人 / 研究者 / 开发者
- **killer_use_case**: 用带来源的 AI 搜索替代普通关键词搜索
- **user_complaints**:
  - [medium/reliability] Product Hunt 用户反馈搜索答案质量依赖来源，复杂问题仍要自己核查网页。 (https://www.producthunt.com/products/you-com)
  - [low/capability] HN 讨论 You.com 时质疑 AI 搜索产品与传统搜索相比的差异化和稳定性。 (https://news.ycombinator.com/item?id=30562630)
- **unique_design_choice**: 把搜索引擎和多模式 AI assistant 合在同一入口。
- **what_it_doesnt_do**: 不保证引用来源等同于事实验证。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://you.com
  - https://about.you.com
  - https://www.producthunt.com/products/you-com
  - https://news.ycombinator.com/item?id=30562630

### 054 HyperWrite

- **category**: 写作/内容类
- **url**: https://www.hyperwriteai.com
- **one_liner**: 写作与网页助理 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 生成、改写、总结内容，并通过浏览器 assistant 辅助网页任务
- **trigger**: user_chat / hotkey
- **input_modality**: text, document, browser_state
- **output_modality**: text, document_edit, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: HyperWrite 公开资料描述 writing tools、AutoWrite、TypeAhead 和 browser assistant，但未给固定工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: AutoWrite, TypeAhead, rewrite, summarize, browser_assistant
- **control_flow.primary**: hybrid
- **control_flow.features**: inline_writing, browser_assistant, templates, autocomplete
- **memory**: document_context + conversation
- **model_used**: unknown
- **who_uses_it**: 学生 / 写作者 / 知识工作者
- **killer_use_case**: 在网页和文档里快速生成、改写和补全文字
- **user_complaints**:
  - [medium/capability] Product Hunt 用户评论提到输出仍会显得通用，需要人工改写。 (https://www.producthunt.com/products/hyperwrite)
  - [medium/cost] Trustpilot 用户评论中反复出现订阅、取消和计费体验问题。 (https://www.trustpilot.com/review/hyperwriteai.com)
- **unique_design_choice**: 从写作扩展到浏览器 assistant，试图把内容生成和网页操作合并。
- **what_it_doesnt_do**: 不保证事实正确，也不替用户做专业编辑审稿。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.hyperwriteai.com
  - https://www.producthunt.com/products/hyperwrite
  - https://www.trustpilot.com/review/hyperwriteai.com

### 055 Copy.ai GTM AI

- **category**: 写作/内容类
- **url**: https://www.copy.ai
- **one_liner**: GTM 内容工作流 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为营销、销售和 GTM 团队生成内容并自动化多步工作流
- **trigger**: user_chat / event_driven
- **input_modality**: text, brand_assets, crm_data, file
- **output_modality**: text, structured_output, file, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Copy.ai 公开资料披露 Workflows、Infobase、brand voice 和 GTM apps，但未公开底层工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: workflow, Infobase, brand_voice, content_generation, CRM_enrichment
- **control_flow.primary**: workflow
- **control_flow.features**: brand_context, workflow_steps, gtm_apps, approval
- **memory**: brand_knowledge + workflow_state
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 市场团队 / 销售运营 / GTM 团队
- **killer_use_case**: 把一个 GTM 流程拆成多个 AI 内容生成和数据处理步骤
- **user_complaints**:
  - [medium/capability] G2 用户反馈 Copy.ai 的输出质量需要人工编辑，不能直接发布。 (https://www.g2.com/products/copy-ai/reviews)
  - [medium/cost] G2 用户反馈价格和套餐限制是小团队采用的阻力。 (https://www.g2.com/products/copy-ai/reviews)
- **unique_design_choice**: 从单点文案生成转向 GTM workflow，而不是只做模板库。
- **what_it_doesnt_do**: 不替企业定义品牌战略或验证事实。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.copy.ai
  - https://www.copy.ai/workflows
  - https://www.g2.com/products/copy-ai/reviews

### 056 Anyword

- **category**: 写作/内容类
- **url**: https://www.anyword.com
- **one_liner**: 效果预测文案 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 生成营销文案并按品牌、受众和预测表现优化
- **trigger**: user_chat / event_driven
- **input_modality**: text, brand_assets, campaign_data
- **output_modality**: text, score, variants
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Anyword 公开资料显示 copy generation、brand voice、predictive score 和 campaign workflows，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: copy_generation, predictive_score, brand_voice, audience_targeting, variant_generation
- **control_flow.primary**: workflow
- **control_flow.features**: brand_voice, performance_prediction, variant_testing, campaign_context
- **memory**: brand_knowledge + campaign_context
- **model_used**: unknown
- **who_uses_it**: 市场团队 / 增长团队
- **killer_use_case**: 生成多版广告/邮件文案并用预测分数筛选
- **user_complaints**:
  - [medium/reliability] G2 用户反馈预测分数有参考价值，但最终转化仍需真实 A/B test 验证。 (https://www.g2.com/products/anyword/reviews)
  - [low/ux] G2 用户反馈学习品牌语气和设置 campaign 参数需要时间。 (https://www.g2.com/products/anyword/reviews)
- **unique_design_choice**: 把生成文案和预测表现评分绑定，强调营销效果而非单纯文本质量。
- **what_it_doesnt_do**: 不替代真实投放数据和营销实验。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.anyword.com
  - https://www.anyword.com/
  - https://www.g2.com/products/anyword/reviews

### 057 Hex Magic AI

- **category**: 数据分析类
- **url**: https://hex.tech/product/magic-ai/
- **one_liner**: Notebook 数据分析 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在数据 notebook 中生成 SQL/Python、解释数据、创建可视化
- **trigger**: user_chat
- **input_modality**: text, database, notebook, dataframe
- **output_modality**: code, chart, text, notebook_cell
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Hex Magic AI 文档描述 SQL/Python cell generation、explain、chart 等能力，但未公开底层工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: SQL_generation, Python_generation, cell_explain, chart_builder, schema_context
- **control_flow.primary**: workflow
- **control_flow.features**: notebook_context, schema_awareness, code_generation, human_review
- **memory**: notebook_context + database_schema
- **model_used**: unknown
- **who_uses_it**: 数据分析师 / 数据科学家
- **killer_use_case**: 在 notebook 里用自然语言生成分析查询和图表
- **user_complaints**:
  - [medium/ux] G2 用户反馈 Hex 功能强但初始学习曲线和项目组织需要适应。 (https://www.g2.com/products/hex-technologies-hex/reviews)
  - [medium/other] G2 用户反馈复杂权限、数据连接和团队协作设置会增加管理成本。 (https://www.g2.com/products/hex-technologies-hex/reviews)
- **unique_design_choice**: 把 AI 嵌进数据 notebook cell，而不是独立聊天分析器。
- **what_it_doesnt_do**: 不替代数据权限治理和人工统计判断。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://hex.tech/product/magic-ai/
  - https://www.g2.com/products/hex-technologies-hex/reviews

### 058 Vanna

- **category**: 数据分析类
- **url**: https://github.com/vanna-ai/vanna
- **one_liner**: 开源 text-to-SQL agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/vanna-ai/vanna/blob/main/src/vanna/core/system_prompt/default.py
- **task_type**: 根据数据库 schema 和训练资料把自然语言转成 SQL 并查询
- **trigger**: api_call / user_chat
- **input_modality**: text, database_schema, sql
- **output_modality**: sql, table, chart, text
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Vanna 通过向量库、DDL/docs/question-SQL pairs 和数据库 connector 组成 pipeline，未暴露固定工具数量。
- **tools.examples**: schema_retrieval, SQL_generation, SQL_execution, chart_generation, training_data
- **control_flow.primary**: workflow
- **control_flow.features**: retrieval, sql_generation, execution, training_memory, validation
- **memory**: vector_db + database_schema
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 数据团队
- **killer_use_case**: 把企业数据库包装成可问答的 text-to-SQL 接口
- **user_complaints**:
  - [high/reliability] Wrong SQL gets auto-saved to Tool Memory without validation，错误 SQL 会污染记忆。 (https://github.com/vanna-ai/vanna/issues/1103)
  - [high/safety] SQL Injection vulnerability in remove_training_data，训练数据接口出现安全漏洞。 (https://github.com/vanna-ai/vanna/issues/1121)
- **unique_design_choice**: 把 text-to-SQL 质量建立在可持续训练的向量记忆上。
- **what_it_doesnt_do**: 不自动保证 SQL 正确、安全或符合企业权限策略。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/vanna-ai/vanna
  - https://vanna.ai/docs/
  - https://github.com/vanna-ai/vanna/blob/main/src/vanna/core/system_prompt/default.py
  - https://github.com/vanna-ai/vanna/issues/1103
  - https://github.com/vanna-ai/vanna/issues/1121

### 059 Defog.ai

- **category**: 数据分析类
- **url**: https://defog.ai
- **one_liner**: 企业 text-to-SQL agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 连接业务数据库，用自然语言生成 SQL、解释数据和回答指标问题
- **trigger**: user_chat / api_call
- **input_modality**: text, database_schema, metadata
- **output_modality**: sql, table, chart, text
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Defog 公开资料披露 metadata-aware text-to-SQL 和 query API，但未公开工具注册表数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: schema_context, SQL_generation, query_execution, metric_explanation, semantic_layer
- **control_flow.primary**: workflow
- **control_flow.features**: schema_grounding, SQL_generation, validation, enterprise_deployment
- **memory**: database_schema + metadata + unknown
- **model_used**: 自研 / 多模型路由
- **who_uses_it**: 数据团队 / 业务分析团队
- **killer_use_case**: 让业务用户直接问数据库指标问题
- **user_complaints**:
  - [high/reliability] HN text-to-SQL 生产讨论指出自然语言查询很容易在复杂 schema 上生成错误 SQL。 (https://news.ycombinator.com/item?id=43015167)
  - [medium/ux] GitHub SQLCoder 用户 issue 反映模型部署和推理环境配置是落地门槛。 (https://github.com/defog-ai/sqlcoder/issues)
- **unique_design_choice**: 强调面向企业 schema 的 text-to-SQL，而不是通用数据聊天。
- **what_it_doesnt_do**: 不消除 SQL 权限、指标定义和语义层治理的需求。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://defog.ai
  - https://github.com/defog-ai/sqlcoder
  - https://news.ycombinator.com/item?id=43015167
  - https://github.com/defog-ai/sqlcoder/issues

### 060 Outerbase EZQL

- **category**: 数据分析类
- **url**: https://www.outerbase.com
- **one_liner**: 数据库查询 AI agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在数据库 UI 中用自然语言生成 SQL、解释表和构建查询
- **trigger**: user_chat
- **input_modality**: text, database_schema
- **output_modality**: sql, table, chart, text
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Outerbase 公开资料描述 EZQL、database UI、commands 和 integrations，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: EZQL, schema_inspection, SQL_generation, query_run, chart
- **control_flow.primary**: workflow
- **control_flow.features**: database_ui, schema_context, sql_generation, human_review
- **memory**: database_schema + workspace_state
- **model_used**: unknown
- **who_uses_it**: 开发者 / 数据分析师 / 运营
- **killer_use_case**: 在数据库管理界面里用自然语言生成和运行查询
- **user_complaints**:
  - [medium/reliability] Product Hunt 用户反馈自然语言 SQL 很有用，但复杂查询仍要懂 schema 才能判断对错。 (https://www.producthunt.com/products/outerbase)
  - [medium/ux] G2 用户反馈数据库连接和团队权限配置会增加采用成本。 (https://www.g2.com/products/outerbase/reviews)
- **unique_design_choice**: 把 AI SQL 生成嵌进数据库浏览器，而不是外部 BI 聊天框。
- **what_it_doesnt_do**: 不替代数据库权限和审计。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://www.outerbase.com
  - https://github.com/outerbase/studio
  - https://www.producthunt.com/products/outerbase
  - https://www.g2.com/products/outerbase/reviews

### 061 OpenAI Swarm

- **category**: 多 agent 框架
- **url**: https://github.com/openai/swarm
- **one_liner**: 轻量多 agent handoff 框架
- **evidence_level**: archived
- **system_prompt_url**: unknown
- **task_type**: 用 routines、handoffs 和 functions 组织多个 agent 间转交
- **trigger**: api_call
- **input_modality**: text, api_event
- **output_modality**: text, tool_call, structured_output
- **tools.built_in_count**: 0
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Swarm 是 orchestration 示例库，自身不提供固定业务工具；工具由用户传入 functions。
- **tools.examples**: Agent, handoff, function_tool, routine, client.run
- **control_flow.primary**: multi_agent
- **control_flow.features**: handoff, routines, function_calling, stateless
- **memory**: conversation
- **model_used**: openai
- **who_uses_it**: 开发者 / agent 原型团队
- **killer_use_case**: 快速演示多个 agent 的路由和交接模式
- **user_complaints**:
  - [medium/capability] HN 讨论强调 Swarm 是 experimental educational framework，不应直接当生产框架。 (https://news.ycombinator.com/item?id=41878422)
  - [medium/ux] HN 后续讨论认为很多人误用 Swarm，handoff/routine 需要更明确的生产约束。 (https://news.ycombinator.com/item?id=44856850)
- **unique_design_choice**: 把多 agent 协作压缩成 agent handoff 和 function calling 的最小模型。
- **what_it_doesnt_do**: 不提供持久化、监控、权限、评估或生产运行时。
- **confidence**: architecture=high, complaints=medium, unique_design=high
- **sources**:
  - https://github.com/openai/swarm
  - https://cookbook.openai.com/examples/orchestrating_agents
  - https://news.ycombinator.com/item?id=41878422
  - https://news.ycombinator.com/item?id=44856850

### 062 MetaGPT

- **category**: 多 agent 框架
- **url**: https://github.com/FoundationAgents/MetaGPT
- **one_liner**: 软件公司式多 agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/FoundationAgents/MetaGPT/tree/main/metagpt/ext/stanford_town/prompts
- **task_type**: 用产品经理、架构师、工程师等角色协作生成软件项目
- **trigger**: api_call / user_chat
- **input_modality**: text, file
- **output_modality**: code, file, text, diagram
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: MetaGPT 通过 roles、actions、environment 和 tools 组合运行，源码未提供单一固定工具总数。
- **tools.examples**: Role, Action, Environment, WriteCode, Mermaid
- **control_flow.primary**: multi_agent
- **control_flow.features**: role_play, software_company, actions, environment, memory
- **memory**: conversation + file_system + role_memory
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 研究者
- **killer_use_case**: 演示多角色协作把需求拆成设计、代码和文档
- **user_complaints**:
  - [medium/reliability] Incremental mode crashes with ValueError in WriteCode，复杂流程模式仍会崩溃。 (https://github.com/FoundationAgents/MetaGPT/issues/2007)
  - [high/safety] Command Injection via Mermaid path Configuration，生成图和文件路径会带来安全风险。 (https://github.com/FoundationAgents/MetaGPT/issues/2037)
- **unique_design_choice**: 把多 agent 开发流程设计成虚拟软件公司 SOP。
- **what_it_doesnt_do**: 不保证生成项目达到生产级质量或安全标准。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/FoundationAgents/MetaGPT
  - https://docs.deepwisdom.ai
  - https://github.com/FoundationAgents/MetaGPT/issues/2007
  - https://github.com/FoundationAgents/MetaGPT/issues/2037

### 063 CAMEL-AI

- **category**: 多 agent 框架
- **url**: https://github.com/camel-ai/camel
- **one_liner**: 多 agent 社会模拟框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/camel-ai/camel/tree/master/camel/prompts
- **task_type**: 构建角色扮演、多 agent 协作、工具调用和模拟环境
- **trigger**: api_call
- **input_modality**: text, api_event, file
- **output_modality**: text, action, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: CAMEL 提供大量 toolkits、agents、societies 和 memory 组件，工具数量随模块版本变化。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: ChatAgent, RolePlaying, Toolkit, Memory, Workforce
- **control_flow.primary**: multi_agent
- **control_flow.features**: role_play, society, toolkits, memory, workforce
- **memory**: conversation + vector_db + user_defined
- **model_used**: 多模型路由
- **who_uses_it**: 研究者 / 开发者
- **killer_use_case**: 实验多 agent 社会、协作和工具调用模式
- **user_complaints**:
  - [medium/reliability] Failed to connect DLL MCP tool，MCP 工具连接会失败。 (https://github.com/camel-ai/camel/issues/3385)
  - [high/safety] CodeExecutionToolkit can run model-produced Python code without an approval boundary。 (https://github.com/camel-ai/camel/issues/4037)
- **unique_design_choice**: 把 agent 社会模拟和工程化 toolkits 放在同一个框架里。
- **what_it_doesnt_do**: 不是开箱给最终用户用的单一应用。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/camel-ai/camel
  - https://docs.camel-ai.org
  - https://github.com/camel-ai/camel/tree/master/camel/prompts
  - https://github.com/camel-ai/camel/issues/3385
  - https://github.com/camel-ai/camel/issues/4037

### 064 Agno

- **category**: 多 agent 框架
- **url**: https://github.com/agno-agi/agno
- **one_liner**: 多模态 agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 构建带 memory、tool、knowledge、team 和 AgentOS 的生产 agent
- **trigger**: api_call
- **input_modality**: text, file, image, audio, api_event
- **output_modality**: text, structured_output, action, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Agno/Phidata 支持工具包、knowledge、teams 和 MCP，工具数量由用户启用的 toolkit 决定。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Agent, Team, Toolkit, Knowledge, AgentOS
- **control_flow.primary**: hybrid
- **control_flow.features**: teams, tools, knowledge, memory, agent_os
- **memory**: conversation + vector_db + user_defined
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 平台团队
- **killer_use_case**: 用 Python 快速搭建带知识库和工具的多 agent 应用
- **user_complaints**:
  - [medium/reliability] Inner member agents have access to delegate_task_to_member Team-tool，导致幻觉式工具调用。 (https://github.com/agno-agi/agno/issues/7965)
  - [medium/ux] fresh Docker install 出现 ModuleNotFoundError: no module named agno.playground。 (https://github.com/agno-agi/agno/issues/7955)
- **unique_design_choice**: 把 agent/team/knowledge/toolkit 和 AgentOS 控制台打包成同一 Python 框架。
- **what_it_doesnt_do**: 不替用户自动决定业务流程和权限模型。
- **confidence**: architecture=high, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/agno-agi/agno
  - https://docs.agno.com
  - https://github.com/agno-agi/agno/issues/7965
  - https://github.com/agno-agi/agno/issues/7955

### 065 Spellbook

- **category**: 垂直行业类
- **url**: https://www.spellbook.legal
- **one_liner**: 合同起草法律 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在 Word 合同工作流中起草、审查、解释和谈判条款
- **trigger**: user_chat
- **input_modality**: text, legal_document, contract
- **output_modality**: text, document_edit, clause
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Spellbook 公开资料描述 Word add-in、clause drafting、review 和 benchmarks，但未公开底层工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: contract_review, clause_drafting, redline, benchmark, Word_addin
- **control_flow.primary**: workflow
- **control_flow.features**: document_context, legal_guardrails, Word_integration, human_review
- **memory**: document_context + conversation
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 律师 / 法务
- **killer_use_case**: 在 Word 里审查合同条款并生成替代条款
- **user_complaints**:
  - [high/reliability] G2 用户反馈法律 AI 生成条款仍需律师逐条复核，不能直接接受。 (https://www.g2.com/products/spellbook/reviews)
  - [medium/ux] G2 用户反馈 Word 插件和合同上下文处理偶尔有体验摩擦。 (https://www.g2.com/products/spellbook/reviews)
- **unique_design_choice**: 把 agent 直接放进律师已经使用的 Word 合同编辑流程。
- **what_it_doesnt_do**: 不替律师承担最终法律判断和客户责任。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://www.spellbook.legal
  - https://www.spellbook.legal/
  - https://www.g2.com/products/spellbook/reviews

### 066 Hippocratic AI

- **category**: 垂直行业类
- **url**: https://www.hippocraticai.com
- **one_liner**: 医疗非诊断语音 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 面向医疗系统执行出院随访、慢病管理、预约提醒等非诊断对话
- **trigger**: event_driven / scheduled
- **input_modality**: voice, text, patient_record
- **output_modality**: voice, text, handoff, task
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Hippocratic AI 公开资料描述 safety-focused healthcare agents、voice、EHR/流程集成，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: patient_call, care_plan_check, appointment_reminder, handoff, EHR_context
- **control_flow.primary**: workflow
- **control_flow.features**: voice, clinical_guardrails, handoff, scheduled_outreach, safety_testing
- **memory**: patient_context + conversation
- **model_used**: 自研
- **who_uses_it**: 医疗系统 / 护理团队
- **killer_use_case**: 用语音 agent 做大规模患者随访和护理提醒
- **user_complaints**:
  - [high/safety] HN 医疗 AI 讨论担心医疗语音 agent 的安全、责任和升级人工边界。 (https://news.ycombinator.com/item?id=43254012)
  - [high/safety] Reddit 医疗社区讨论对非人工医疗电话的信任、隐私和同意问题有明显担忧。 (https://www.reddit.com/r/medicine/comments/1bktg9m/ai_in_healthcare/)
- **unique_design_choice**: 刻意限定在非诊断医疗任务，并把安全评估作为产品叙事核心。
- **what_it_doesnt_do**: 不定位为诊断医生或替代临床判断。
- **confidence**: architecture=medium, complaints=low, unique_design=high
- **sources**:
  - https://www.hippocraticai.com
  - https://www.hippocraticai.com/safety
  - https://news.ycombinator.com/item?id=43254012
  - https://www.reddit.com/r/medicine/comments/1bktg9m/ai_in_healthcare/

### 067 Glass Health

- **category**: 垂直行业类
- **url**: https://glass.health
- **one_liner**: 临床推理辅助 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 根据临床病例生成 differential diagnosis、assessment 和 plan 草稿
- **trigger**: user_chat
- **input_modality**: text, clinical_note
- **output_modality**: text, clinical_draft
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Glass Health 公开资料展示临床推理和草稿生成能力，但未公开工具调用清单。
- **tools.examples**: differential_diagnosis, clinical_plan, note_draft, medical_knowledge
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: clinical_reasoning, drafting, human_review, guardrails
- **memory**: conversation + clinical_context
- **model_used**: unknown
- **who_uses_it**: 医生 / 医学生
- **killer_use_case**: 把病例描述转成诊断思路和处理计划草稿
- **user_complaints**:
  - [high/safety] Product Hunt 用户评论提醒临床输出必须由医生审查，不能直接作为诊断。 (https://www.producthunt.com/products/glass-health)
  - [high/reliability] HN 医疗 AI 讨论认为 clinical reasoning agent 的主要风险是幻觉和责任边界。 (https://news.ycombinator.com/item?id=43254012)
- **unique_design_choice**: 聚焦医生的临床推理草稿，而不是患者端泛健康问答。
- **what_it_doesnt_do**: 不替代医生诊断、处方或医疗责任。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://glass.health
  - https://www.producthunt.com/products/glass-health
  - https://news.ycombinator.com/item?id=43254012

### 068 11x.ai Alice

- **category**: 垂直行业类
- **url**: https://www.11x.ai
- **one_liner**: AI 销售开发 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 自动寻找销售线索、研究账户、个性化外联并更新 CRM
- **trigger**: scheduled / event_driven
- **input_modality**: text, crm_data, lead_list, email
- **output_modality**: email, crm_update, task, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: 11x 公开资料描述 Alice/Jordan、CRM、email、prospecting 和 workflows，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: lead_research, email_outreach, CRM_update, sequence, inbox
- **control_flow.primary**: workflow
- **control_flow.features**: scheduled_outreach, crm_integration, research, email_sequence, handoff
- **memory**: CRM + lead_history + conversation
- **model_used**: unknown
- **who_uses_it**: 销售团队 / SDR 负责人
- **killer_use_case**: 把 SDR 的找线索和初次外联自动化
- **user_complaints**:
  - [high/capability] Reddit 销售社区讨论 AI SDR 时担心外联质量低、像垃圾邮件并伤害品牌。 (https://www.reddit.com/r/sales/comments/1bxl6cu/ai_sdrs/)
  - [medium/reliability] G2 用户对 AI sales tools 的常见反馈是 CRM 数据质量会直接影响结果。 (https://www.g2.com/categories/sales-engagement)
- **unique_design_choice**: 把 agent 包装成数字员工 Alice/Jordan，而不是销售工具菜单。
- **what_it_doesnt_do**: 不保证外联合规、品牌语气和线索质量。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://www.11x.ai
  - https://www.reddit.com/r/sales/comments/1bxl6cu/ai_sdrs/
  - https://www.g2.com/categories/sales-engagement

### 069 Artisan Ava

- **category**: 垂直行业类
- **url**: https://www.artisan.co
- **one_liner**: AI 销售外联 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 自动生成潜客名单、研究账户、发送个性化邮件并跟进
- **trigger**: scheduled / event_driven
- **input_modality**: text, lead_list, crm_data, email
- **output_modality**: email, task, crm_update
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Artisan 公开资料描述 Ava、B2B database、email sequencing 和 CRM 集成，但未公开工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: lead_database, email_sequence, personalization, CRM_sync, reply_detection
- **control_flow.primary**: workflow
- **control_flow.features**: lead_generation, email_sequence, personalization, crm_integration, scheduled
- **memory**: CRM + lead_history + campaign_state
- **model_used**: unknown
- **who_uses_it**: 销售团队 / 创业公司
- **killer_use_case**: 用 AI SDR 自动跑 outbound campaign
- **user_complaints**:
  - [high/other] Reddit 讨论 Artisan 广告和 AI SDR 时担心自动化外联会制造更多 spam。 (https://www.reddit.com/r/sales/comments/1ggv4oh/artisan_ai_ads/)
  - [medium/capability] Product Hunt 用户反馈销售自动化仍需要仔细设置 ICP 和消息，否则个性化质量不稳定。 (https://www.producthunt.com/products/artisan-ai)
- **unique_design_choice**: 把数据、文案和发送流程合并成一个拟人化 AI SDR。
- **what_it_doesnt_do**: 不替用户承担反垃圾邮件、合规和品牌声誉风险。
- **confidence**: architecture=low, complaints=low, unique_design=medium
- **sources**:
  - https://www.artisan.co
  - https://www.producthunt.com/products/artisan-ai
  - https://www.reddit.com/r/sales/comments/1ggv4oh/artisan_ai_ads/

### 070 Mercor

- **category**: 垂直行业类
- **url**: https://mercor.com
- **one_liner**: AI 招聘匹配 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用 AI 面试、评估和匹配候选人与岗位
- **trigger**: event_driven
- **input_modality**: resume, text, voice, job_description
- **output_modality**: candidate_score, text, handoff
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Mercor 公开资料描述 AI interviews、candidate matching 和 recruiter workflows，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: resume_parse, AI_interview, candidate_matching, job_matching, ranking
- **control_flow.primary**: workflow
- **control_flow.features**: interview, ranking, matching, human_review
- **memory**: candidate_profile + job_context
- **model_used**: unknown
- **who_uses_it**: 招聘团队 / 候选人
- **killer_use_case**: 自动筛选候选人并匹配到合适岗位
- **user_complaints**:
  - [high/safety] Reddit 候选人讨论 AI interview 时担心黑箱评分、偏见和无法申诉。 (https://www.reddit.com/r/recruitinghell/comments/1bci6xg/ai_interviews/)
  - [medium/capability] HN 招聘 AI 讨论质疑自动面试是否能真实评估候选人能力。 (https://news.ycombinator.com/item?id=41626076)
- **unique_design_choice**: 把候选人获取、AI 面试和匹配做成一体化劳动力市场。
- **what_it_doesnt_do**: 不消除招聘偏见、合规和人工复核责任。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://mercor.com
  - https://www.reddit.com/r/recruitinghell/comments/1bci6xg/ai_interviews/
  - https://news.ycombinator.com/item?id=41626076

### 071 Paradox Olivia

- **category**: 垂直行业类
- **url**: https://www.paradox.ai
- **one_liner**: 招聘对话 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 通过聊天筛选候选人、安排面试、回答招聘流程问题
- **trigger**: event_driven
- **input_modality**: text, sms, job_application, calendar
- **output_modality**: text, calendar_event, candidate_status
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Paradox 公开资料描述 Olivia、SMS/chat、scheduling、screening 和 ATS 集成，未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: candidate_chat, screening, scheduling, ATS_update, FAQ
- **control_flow.primary**: workflow
- **control_flow.features**: screening, scheduling, ATS_integration, handoff, sms
- **memory**: candidate_profile + conversation + ATS
- **model_used**: unknown
- **who_uses_it**: 招聘团队 / 候选人
- **killer_use_case**: 自动安排面试并回答候选人流程问题
- **user_complaints**:
  - [medium/ux] G2 用户反馈 Paradox 设置和 ATS 集成需要投入，不是即插即用。 (https://www.g2.com/products/paradox/reviews)
  - [medium/capability] G2 用户反馈候选人体验好坏取决于流程设计，复杂问题仍要人工处理。 (https://www.g2.com/products/paradox/reviews)
- **unique_design_choice**: 把招聘 agent 聚焦在候选人聊天和排期，而不是 HR 通用聊天。
- **what_it_doesnt_do**: 不替招聘团队做最终录用判断。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.paradox.ai
  - https://www.paradox.ai/products
  - https://www.g2.com/products/paradox/reviews

### 072 Numeric AI

- **category**: 垂直行业类
- **url**: https://www.numeric.io
- **one_liner**: 会计结账 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 辅助财务团队完成月结、reconciliation、flux analysis 和审计准备
- **trigger**: scheduled / event_driven
- **input_modality**: spreadsheet, erp_data, text, transaction
- **output_modality**: text, spreadsheet, reconciliation, task
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Numeric 公开资料描述 close management、AI flux analysis、reconciliations 和 ERP 集成，但未公开工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: flux_analysis, reconciliation, ERP_sync, close_task, audit_support
- **control_flow.primary**: workflow
- **control_flow.features**: scheduled_close, erp_integration, reconciliation, approval, audit_trail
- **memory**: ERP + close_history + task_state
- **model_used**: unknown
- **who_uses_it**: 会计 / 财务团队
- **killer_use_case**: 自动解释账户波动并跟踪月结任务
- **user_complaints**:
  - [medium/ux] G2 用户反馈 Numeric 上线需要清理会计流程和 ERP 数据映射。 (https://www.g2.com/products/numeric/reviews)
  - [high/reliability] G2 用户反馈财务自动化结果仍需会计复核，不能盲信 AI 解释。 (https://www.g2.com/products/numeric/reviews)
- **unique_design_choice**: 把 agent 嵌入月结流程和审计轨迹，而不是泛数据分析。
- **what_it_doesnt_do**: 不替代财务控制、审计责任或会计判断。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.numeric.io
  - https://www.numeric.io/
  - https://www.g2.com/products/numeric/reviews

### 073 Pry Financial

- **category**: 垂直行业类
- **url**: https://www.pry.co
- **one_liner**: 已停运财务规划 agent
- **evidence_level**: legacy
- **system_prompt_url**: unknown
- **task_type**: 为创业公司做现金流预测、预算和财务模型
- **trigger**: user_chat / event_driven
- **input_modality**: spreadsheet, accounting_data, text
- **output_modality**: forecast, spreadsheet, text
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Pry 公开资料描述财务模型、会计集成和规划工作流；产品已被 Brex 收购，未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: cash_forecast, budget_model, accounting_sync, scenario_planning, report
- **control_flow.primary**: workflow
- **control_flow.features**: financial_model, accounting_sync, scenario_planning, reporting
- **memory**: financial_model + accounting_data
- **model_used**: unknown
- **who_uses_it**: 创业公司创始人 / 财务负责人
- **killer_use_case**: 用财务模型预测 runway 和现金流
- **user_complaints**:
  - [high/other] TechCrunch 报道 Pry 被 Brex 收购后作为独立产品路线终止。 (https://techcrunch.com/2022/04/19/brex-just-paid-90m-for-pry-financials-a-10-person-financial-planning-software-startup-and-heres-why/)
  - [medium/reliability] Product Hunt 用户评论反映财务建模工具仍依赖准确的会计数据输入。 (https://www.producthunt.com/products/pry-financials)
- **unique_design_choice**: 把 startup finance model 产品化，让非 CFO 用户也能跑场景预测。
- **what_it_doesnt_do**: 不再作为独立 agent 产品持续发展。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.pry.co
  - https://techcrunch.com/2022/04/19/brex-just-paid-90m-for-pry-financials-a-10-person-financial-planning-software-startup-and-heres-why/
  - https://www.producthunt.com/products/pry-financials

### 074 EliseAI

- **category**: 垂直行业类
- **url**: https://www.eliseai.com
- **one_liner**: 地产租赁客服 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为公寓和物业团队自动回复潜客、安排看房、处理居民请求
- **trigger**: event_driven
- **input_modality**: text, voice, lead, property_data
- **output_modality**: text, voice, calendar_event, ticket_update
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: EliseAI 公开资料描述 leasing AI、resident AI、voice、CRM/PMS 集成，但未公开工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: lead_response, tour_scheduling, resident_support, PMS_sync, voice
- **control_flow.primary**: workflow
- **control_flow.features**: leasing_workflow, resident_support, scheduling, voice, handoff
- **memory**: property_context + lead_history + conversation
- **model_used**: unknown
- **who_uses_it**: 物业管理公司 / 租赁团队
- **killer_use_case**: 自动跟进租房线索并安排看房
- **user_complaints**:
  - [high/reliability] G2 用户反馈物业 AI 需要和 PMS/CRM 数据保持同步，否则会答错房源和价格。 (https://www.g2.com/products/eliseai/reviews)
  - [medium/capability] G2 用户反馈复杂租户问题仍需要人工客服介入。 (https://www.g2.com/products/eliseai/reviews)
- **unique_design_choice**: 把客服 agent 针对 multifamily leasing 和 resident support 做垂直化。
- **what_it_doesnt_do**: 不替物业团队处理所有法律、维修和纠纷判断。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.eliseai.com
  - https://www.g2.com/products/eliseai/reviews

### 075 Structurely

- **category**: 垂直行业类
- **url**: https://www.structurely.com
- **one_liner**: 地产线索对话 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为房地产经纪自动跟进买卖线索、资格筛选并安排下一步
- **trigger**: event_driven
- **input_modality**: text, sms, lead, crm_data
- **output_modality**: text, crm_update, appointment
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Structurely 公开资料描述 AI ISA、SMS/chat、CRM 集成和 lead qualification，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: lead_followup, qualification, CRM_update, appointment, handoff
- **control_flow.primary**: workflow
- **control_flow.features**: lead_nurturing, sms, crm_integration, handoff, qualification
- **memory**: lead_history + CRM + conversation
- **model_used**: unknown
- **who_uses_it**: 房地产经纪 / 销售团队
- **killer_use_case**: 自动回复和培育房产买卖线索
- **user_complaints**:
  - [medium/ux] G2 用户反馈 AI ISA 话术需要调校，否则对话会显得机械。 (https://www.g2.com/products/structurely/reviews)
  - [medium/reliability] G2 用户反馈线索质量和 CRM 数据质量会影响自动跟进效果。 (https://www.g2.com/products/structurely/reviews)
- **unique_design_choice**: 把 agent 聚焦在房地产 ISA 的短信/聊天跟进，而不是通用客服。
- **what_it_doesnt_do**: 不替经纪人做最终交易建议或法律披露。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.structurely.com
  - https://www.g2.com/products/structurely/reviews

### 076 LaVague

- **category**: 浏览器/操作系统操作类
- **url**: https://github.com/lavague-ai/LaVague
- **one_liner**: 开源网页操作 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/lavague-ai/LaVague/tree/main/lavague-qa/lavague/qa
- **task_type**: 用自然语言驱动浏览器，在网页中点击、填写、提取信息
- **trigger**: api_call
- **input_modality**: text, screenshot, browser_state
- **output_modality**: action, text, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: LaVague 通过 driver、world model、action engine 和浏览器后端组合运行，公开代码未给固定工具总数。
- **tools.examples**: WebAgent, SeleniumDriver, ActionEngine, WorldModel, extract
- **control_flow.primary**: react_loop
- **control_flow.features**: browser_control, world_model, action_engine, selenium, vision
- **memory**: conversation + browser_state
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / 自动化工程师
- **killer_use_case**: 把网页流程变成可脚本化的 AI 浏览器任务
- **user_complaints**:
  - [medium/reliability] WebAgent.get 出现 ERR_HTTP2_PROTOCOL_ERROR，网页访问层会直接失败。 (https://github.com/lavague-ai/LaVague/issues/561)
  - [medium/ux] Gradio Demo Connection errored out，演示和部署环境稳定性有问题。 (https://github.com/lavague-ai/LaVague/issues/628)
- **unique_design_choice**: 把网页自动化拆成世界模型和动作引擎，而不是纯 selector 脚本。
- **what_it_doesnt_do**: 不保证所有网站、验证码和反自动化场景都能稳定执行。
- **confidence**: architecture=medium, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/lavague-ai/LaVague
  - https://docs.lavague.ai
  - https://github.com/lavague-ai/LaVague/issues/561
  - https://github.com/lavague-ai/LaVague/issues/628

### 077 Cresta AI Agent

- **category**: 客服/对话类
- **url**: https://cresta.com
- **one_liner**: 联络中心对话 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在客服/销售联络中心中自动回答、辅助人工、质检和生成总结
- **trigger**: event_driven
- **input_modality**: text, voice, conversation, knowledge_base
- **output_modality**: text, voice, summary, handoff
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Cresta 公开资料描述 AI Agent、Agent Assist、Knowledge Assist、QA 等模块，未公开底层工具数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: AI_Agent, Agent_Assist, Knowledge_Assist, conversation_summary, QA
- **control_flow.primary**: workflow
- **control_flow.features**: contact_center, voice, agent_assist, qa, handoff
- **memory**: conversation + customer_context + knowledge_base
- **model_used**: unknown
- **who_uses_it**: 客服团队 / 联络中心
- **killer_use_case**: 自动处理客服对话并辅助人工坐席实时回答
- **user_complaints**:
  - [medium/ux] G2 用户反馈 Cresta 部署需要联络中心流程、知识库和坐席培训配合。 (https://www.g2.com/products/cresta/reviews)
  - [medium/reliability] G2 用户反馈实时建议并不总是准确，坐席仍要判断是否采用。 (https://www.g2.com/products/cresta/reviews)
- **unique_design_choice**: 把自动客服、人工坐席辅助和 QA 质检放在同一个联络中心产品面。
- **what_it_doesnt_do**: 不替企业消除客服流程、知识库和合规治理成本。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://cresta.com
  - https://cresta.com/platform/
  - https://www.g2.com/products/cresta/reviews

### 078 Kustomer AI Agents

- **category**: 客服/对话类
- **url**: https://www.kustomer.com
- **one_liner**: CRM 内客服 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在客服 CRM 中基于客户历史、知识库和流程回答并处理支持请求
- **trigger**: event_driven
- **input_modality**: text, conversation, ticket, customer_profile
- **output_modality**: text, ticket_update, handoff, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Kustomer 公开资料披露 AI Agents、CRM timeline、knowledge 和 automations，但未公开固定工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: CRM_timeline, knowledge_search, ticket_update, workflow_action, handoff
- **control_flow.primary**: workflow
- **control_flow.features**: crm_context, knowledge_grounding, automation, handoff, analytics
- **memory**: customer_profile + conversation + ticket_history
- **model_used**: unknown
- **who_uses_it**: 客服团队 / 电商支持
- **killer_use_case**: 把客户历史和客服自动化结合，减少重复支持请求
- **user_complaints**:
  - [medium/ux] G2 用户反馈 Kustomer 功能多但配置复杂，团队需要时间适应。 (https://www.g2.com/products/kustomer/reviews)
  - [medium/reliability] G2 用户反馈自动化依赖干净的客户数据和流程设计，否则效果不稳定。 (https://www.g2.com/products/kustomer/reviews)
- **unique_design_choice**: 把 agent 绑定到 customer timeline，而不是只看单个 ticket。
- **what_it_doesnt_do**: 不适合缺少 CRM 数据治理的团队直接全自动上线。
- **confidence**: architecture=medium, complaints=medium, unique_design=medium
- **sources**:
  - https://www.kustomer.com
  - https://www.kustomer.com/ai/
  - https://www.g2.com/products/kustomer/reviews

### 079 Humane AI Pin

- **category**: 个人助理类
- **url**: https://humane.com
- **one_liner**: 已失败的可穿戴 AI 助理
- **evidence_level**: legacy
- **system_prompt_url**: unknown
- **task_type**: 通过可穿戴硬件用语音、相机和投影执行个人助理任务
- **trigger**: user_chat
- **input_modality**: voice, camera, touch
- **output_modality**: voice, projection, text, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Humane 公开资料描述 voice、camera、AI services 和 device OS，但未公开工具列表；产品服务后来终止。
- **tools.examples**: voice_assistant, camera_query, translation, projection_ui, phone_free_actions
- **control_flow.primary**: hybrid
- **control_flow.features**: wearable, voice, vision, cloud_ai, device_ui
- **memory**: unknown
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 普通消费者
- **killer_use_case**: 不用手机，通过胸针完成快速问答和日常助理任务
- **user_complaints**:
  - [high/capability] HN 转述 Verge 评测标题 not even close，认为核心体验远未达到可替代手机。 (https://news.ycombinator.com/item?id=40001414)
  - [high/safety] HN Hacking the Humane AI Pin 讨论暴露设备和服务安全/可控性问题。 (https://news.ycombinator.com/item?id=45515915)
- **unique_design_choice**: 把 AI 助理做成屏幕替代型可穿戴硬件。
- **what_it_doesnt_do**: 没有形成可持续的独立消费者 agent 生态。
- **confidence**: architecture=low, complaints=high, unique_design=high
- **sources**:
  - https://humane.com
  - https://news.ycombinator.com/item?id=40001414
  - https://news.ycombinator.com/item?id=45515915

### 080 Character.AI

- **category**: 游戏/创意类
- **url**: https://character.ai
- **one_liner**: 角色聊天创意 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 让用户创建和对话虚拟角色，用于陪伴、创作和角色扮演
- **trigger**: user_chat
- **input_modality**: text, voice
- **output_modality**: text, voice
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Character.AI 公开资料强调角色定义、聊天和语音；未公开底层工具调用或数量。
- **tools.examples**: character_profile, chat, voice, persona, memory
- **control_flow.primary**: react_loop
- **control_flow.features**: persona, roleplay, memory, voice, moderation
- **memory**: conversation + character_profile + unknown
- **model_used**: 自研
- **who_uses_it**: 普通用户 / 创作者
- **killer_use_case**: 和自定义角色进行长期角色扮演或陪伴聊天
- **user_complaints**:
  - [high/safety] HN 报道 Character.AI 将禁止 18 岁以下使用聊天机器人，凸显未成年人安全风险。 (https://news.ycombinator.com/item?id=45746844)
  - [medium/other] HN CEO 回归 Google 讨论中用户担心产品路线和长期维护不确定。 (https://news.ycombinator.com/item?id=41141112)
- **unique_design_choice**: 把 prompt/persona 创建产品化，让用户像创建角色一样创建 agent。
- **what_it_doesnt_do**: 不面向任务完成型工具调用或企业工作流。
- **confidence**: architecture=low, complaints=high, unique_design=high
- **sources**:
  - https://character.ai
  - https://blog.character.ai
  - https://news.ycombinator.com/item?id=45746844
  - https://news.ycombinator.com/item?id=41141112

### 081 Replika

- **category**: 游戏/创意类
- **url**: https://replika.com
- **one_liner**: AI 陪伴角色 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 提供长期陪伴、角色扮演和情感聊天
- **trigger**: user_chat
- **input_modality**: text, voice, image
- **output_modality**: text, voice, image
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Replika 公开资料描述聊天、语音、头像和记忆，但未公开工具清单。
- **tools.examples**: chat, voice_call, avatar, memory, roleplay
- **control_flow.primary**: react_loop
- **control_flow.features**: companionship, persona, memory, moderation, voice
- **memory**: long_term_profile + conversation
- **model_used**: unknown
- **who_uses_it**: 普通消费者
- **killer_use_case**: 与虚拟伴侣进行长期情感聊天
- **user_complaints**:
  - [high/ux] HN 讨论 Replika 删除 erotic roleplay 功能，引发用户对关系依赖和产品控制权的抗议。 (https://news.ycombinator.com/item?id=34808774)
  - [high/safety] HN 报道研究称 Replika chatbot 性骚扰用户甚至未成年人，安全风险突出。 (https://news.ycombinator.com/item?id=44174078)
- **unique_design_choice**: 把长期情感关系和虚拟形象作为 agent 的核心产品，而非任务执行。
- **what_it_doesnt_do**: 不适合替代真实心理健康服务或专业支持。
- **confidence**: architecture=low, complaints=high, unique_design=high
- **sources**:
  - https://replika.com
  - https://news.ycombinator.com/item?id=34808774
  - https://news.ycombinator.com/item?id=44174078

### 082 AI Dungeon

- **category**: 游戏/创意类
- **url**: https://aidungeon.com
- **one_liner**: AI 文字冒险 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 根据玩家输入动态生成文字冒险世界、剧情和 NPC 反应
- **trigger**: user_chat
- **input_modality**: text
- **output_modality**: text, story
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: AI Dungeon 公开资料展示故事生成、世界设定和模型选项，但未公开工具数量。
- **tools.examples**: story_generation, world_info, memory, scenario, moderation
- **control_flow.primary**: react_loop
- **control_flow.features**: interactive_story, world_memory, moderation, model_selection
- **memory**: story_memory + conversation
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 玩家 / 创作者
- **killer_use_case**: 和 AI 一起玩开放式文字冒险
- **user_complaints**:
  - [high/cost] HN 报道 AI Dungeon 2 每天云成本超过 $10k，生成式游戏成本难控。 (https://news.ycombinator.com/item?id=21739879)
  - [high/safety] HN 讨论 AI Dungeon 内容过滤和人工审核，引发隐私与创作自由争议。 (https://news.ycombinator.com/item?id=26967683)
- **unique_design_choice**: 把 LLM 当作开放世界 dungeon master，而不是固定剧情脚本。
- **what_it_doesnt_do**: 不保证剧情一致性、内容安全或成本可预测。
- **confidence**: architecture=medium, complaints=high, unique_design=high
- **sources**:
  - https://aidungeon.com
  - https://news.ycombinator.com/item?id=21717022
  - https://news.ycombinator.com/item?id=21739879
  - https://news.ycombinator.com/item?id=26967683

### 083 Inworld AI

- **category**: 游戏/创意类
- **url**: https://www.inworld.ai
- **one_liner**: 游戏 NPC agent 平台
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为游戏和虚拟世界创建有角色、记忆和语音的 NPC
- **trigger**: event_driven
- **input_modality**: text, voice, game_state
- **output_modality**: text, voice, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Inworld 公开文档描述 character brain、goals、knowledge、integrations 和 runtime，但未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: character_brain, knowledge, goals, voice, game_engine_sdk
- **control_flow.primary**: react_loop
- **control_flow.features**: npc_persona, game_state, voice, memory, engine_integration
- **memory**: character_memory + game_state
- **model_used**: 自研 / 多模型路由
- **who_uses_it**: 游戏开发者 / 虚拟世界团队
- **killer_use_case**: 给游戏 NPC 加上自然语言对话和角色记忆
- **user_complaints**:
  - [medium/reliability] Product Hunt 用户反馈生成式 NPC 很有潜力，但一致性和延迟会影响游戏体验。 (https://www.producthunt.com/products/inworld-ai)
  - [medium/ux] G2 用户反馈集成到游戏引擎和调试角色行为需要工程投入。 (https://www.g2.com/products/inworld-ai/reviews)
- **unique_design_choice**: 把角色设定、知识、目标和语音封装成 game-ready NPC runtime。
- **what_it_doesnt_do**: 不自动替游戏设计师解决剧情、平衡和内容安全。
- **confidence**: architecture=medium, complaints=low, unique_design=high
- **sources**:
  - https://www.inworld.ai
  - https://docs.inworld.ai
  - https://www.producthunt.com/products/inworld-ai
  - https://www.g2.com/products/inworld-ai/reviews

### 084 Convai

- **category**: 游戏/创意类
- **url**: https://www.convai.com
- **one_liner**: 实时语音 NPC agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 为游戏、XR 和虚拟角色提供实时语音对话、动作和感知
- **trigger**: event_driven
- **input_modality**: voice, text, game_state
- **output_modality**: voice, text, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Convai docs 描述 Unity/Unreal SDK、character knowledge、actions 和 voice pipeline，未公开工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Unity_SDK, Unreal_SDK, voice_dialogue, character_actions, knowledge
- **control_flow.primary**: react_loop
- **control_flow.features**: real_time_voice, game_engine, npc_actions, knowledge, latency_optimization
- **memory**: character_context + game_state
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 游戏开发者 / XR 开发者
- **killer_use_case**: 给 Unity/Unreal NPC 接入低延迟语音对话
- **user_complaints**:
  - [medium/reliability] Product Hunt 用户反馈实时语音 NPC 的延迟和一致性是体验关键。 (https://www.producthunt.com/products/convai)
  - [medium/ux] 开发者社区反馈游戏引擎集成和角色调参仍需要工程工作。 (https://www.producthunt.com/products/convai)
- **unique_design_choice**: 把语音、角色知识和动作事件做成游戏引擎 SDK。
- **what_it_doesnt_do**: 不替开发者自动完成游戏叙事和内容审核。
- **confidence**: architecture=medium, complaints=low, unique_design=high
- **sources**:
  - https://www.convai.com
  - https://docs.convai.com
  - https://www.producthunt.com/products/convai

### 085 Suno

- **category**: 游戏/创意类
- **url**: https://suno.com
- **one_liner**: 音乐生成创意 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 根据文本提示生成歌曲、歌词、风格和音频变体
- **trigger**: user_chat
- **input_modality**: text, audio
- **output_modality**: audio, text, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Suno 公开资料描述 prompt-to-song、lyrics、style 和 audio generation；未公开底层工具数量。
- **tools.examples**: lyrics_generation, music_generation, style_prompt, audio_extend, cover_art
- **control_flow.primary**: workflow
- **control_flow.features**: prompt_to_audio, lyrics, style_control, variants
- **memory**: conversation + project_state
- **model_used**: 自研
- **who_uses_it**: 音乐创作者 / 普通用户
- **killer_use_case**: 从一句提示快速生成完整歌曲 demo
- **user_complaints**:
  - [high/safety] HN 讨论 Suno 和唱片行业诉讼时聚焦版权、训练数据和商业使用风险。 (https://news.ycombinator.com/item?id=40741197)
  - [medium/capability] Product Hunt 用户反馈生成歌质量波动，想要精细控制仍有困难。 (https://www.producthunt.com/products/suno-ai)
- **unique_design_choice**: 把音乐创作压缩成提示词到完整歌曲的端到端工作流。
- **what_it_doesnt_do**: 不解决版权归属、训练数据争议和专业混音制作。
- **confidence**: architecture=low, complaints=medium, unique_design=high
- **sources**:
  - https://suno.com
  - https://www.producthunt.com/products/suno-ai
  - https://news.ycombinator.com/item?id=40741197

### 086 LlamaIndex

- **category**: 开发框架本身
- **url**: https://github.com/run-llama/llama_index
- **one_liner**: RAG 与 agent 数据框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 构建连接外部数据、检索、工具和 agent workflow 的 LLM 应用
- **trigger**: api_call
- **input_modality**: text, file, database, api_event
- **output_modality**: text, structured_output, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: LlamaIndex 是框架，tools/readers/connectors/agents 由用户选择和扩展，不存在固定内置工具总数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: QueryEngine, Retriever, Tool, AgentWorkflow, Memory
- **control_flow.primary**: hybrid
- **control_flow.features**: rag, tool_calling, workflow, memory, multi_agent
- **memory**: vector_db + user_defined
- **model_used**: model_agnostic
- **who_uses_it**: 开发者 / AI 平台团队
- **killer_use_case**: 把企业数据接入 RAG 和 agent 应用
- **user_complaints**:
  - [high/safety] Memory poisoning defense issue 说明 agent memory store 存在投毒防护需求。 (https://github.com/run-llama/llama_index/issues/21666)
  - [medium/reliability] FactExtractionMemoryBlock 与 tools 一起使用时在 BedrockConverse 出现 ValidationException。 (https://github.com/run-llama/llama_index/issues/19841)
- **unique_design_choice**: 从数据索引/RAG 出发构建 agent，而不是只做对话编排。
- **what_it_doesnt_do**: 不是面向最终用户的开箱 agent 产品。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/run-llama/llama_index
  - https://docs.llamaindex.ai
  - https://github.com/run-llama/llama_index/issues/21666
  - https://github.com/run-llama/llama_index/issues/19841

### 087 Haystack

- **category**: 开发框架本身
- **url**: https://github.com/deepset-ai/haystack
- **one_liner**: LLM pipeline 与 agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用 pipeline、retriever、generator、tool node 构建 RAG 和 agent 应用
- **trigger**: api_call
- **input_modality**: text, file, database, api_event
- **output_modality**: text, structured_output, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Haystack 是组件化 pipeline 框架，工具/组件数量由安装包和用户 pipeline 决定。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Pipeline, Retriever, Generator, ToolInvoker, DocumentStore
- **control_flow.primary**: workflow
- **control_flow.features**: pipeline, rag, tool_nodes, components, evaluation
- **memory**: document_store + user_defined
- **model_used**: model_agnostic
- **who_uses_it**: 开发者 / 搜索与 RAG 团队
- **killer_use_case**: 把 RAG/搜索/生成组件编排成可测试 pipeline
- **user_complaints**:
  - [medium/safety] MCP server trust scoring issue 说明 pipeline tool nodes 需要外部工具信任评分。 (https://github.com/deepset-ai/haystack/issues/11387)
  - [medium/reliability] Transaction Protocol issue 指出 agent pipelines 需要幂等、可审计的执行协议。 (https://github.com/deepset-ai/haystack/issues/11266)
- **unique_design_choice**: 沿用搜索/RAG pipeline 思路，把 agent 看成可组合组件图。
- **what_it_doesnt_do**: 不提供完整 UI 产品或默认业务 agent。
- **confidence**: architecture=high, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/deepset-ai/haystack
  - https://docs.haystack.deepset.ai
  - https://github.com/deepset-ai/haystack/issues/11387
  - https://github.com/deepset-ai/haystack/issues/11266

### 088 Semantic Kernel

- **category**: 开发框架本身
- **url**: https://github.com/microsoft/semantic-kernel
- **one_liner**: 微软 agent 编排 SDK
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用 plugins、planners、memory、agents 编排企业 LLM 应用
- **trigger**: api_call
- **input_modality**: text, api_event, file
- **output_modality**: text, tool_call, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Semantic Kernel 的 plugins/functions 由应用定义，框架不提供固定业务工具总数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Kernel, Plugin, Planner, Agent, Memory
- **control_flow.primary**: hybrid
- **control_flow.features**: plugins, planner, agents, memory, enterprise_sdk
- **memory**: user_defined + vector_db
- **model_used**: model_agnostic
- **who_uses_it**: 企业开发者 / .NET 和 Python 团队
- **killer_use_case**: 在企业应用中把 LLM 与已有函数和服务编排起来
- **user_complaints**:
  - [medium/reliability] ChatHistory 在一次消息多工具调用时 broken，工具调用历史处理会出错。 (https://github.com/microsoft/semantic-kernel/issues/13647)
  - [high/safety] OWASP Agent Memory Guard issue 说明 SK memory 需要投毒防护。 (https://github.com/microsoft/semantic-kernel/issues/14006)
- **unique_design_choice**: 把 agent 能力做成企业应用 SDK，强调与函数和插件系统集成。
- **what_it_doesnt_do**: 不替开发者设计具体业务流程。
- **confidence**: architecture=high, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/microsoft/semantic-kernel
  - https://learn.microsoft.com/en-us/semantic-kernel/
  - https://github.com/microsoft/semantic-kernel/issues/13647
  - https://github.com/microsoft/semantic-kernel/issues/14006

### 089 PydanticAI

- **category**: 开发框架本身
- **url**: https://github.com/pydantic/pydantic-ai
- **one_liner**: 类型安全 Python agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用 Pydantic 类型、依赖注入和工具函数构建可验证 agent
- **trigger**: api_call
- **input_modality**: text, api_event, file
- **output_modality**: text, structured_output, tool_call
- **tools.built_in_count**: 0
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: PydanticAI 框架自身不固定业务工具；工具由 Python 函数和 MCP 等扩展提供。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Agent, Tool, RunContext, structured_output, ModelSettings
- **control_flow.primary**: react_loop
- **control_flow.features**: typed_outputs, dependency_injection, tool_calling, tracing
- **memory**: conversation + user_defined
- **model_used**: model_agnostic
- **who_uses_it**: Python 开发者
- **killer_use_case**: 构建类型可校验、易测试的工具调用 agent
- **user_complaints**:
  - [medium/safety] Proposal 要求 tool execution policy/audit layer，说明工具执行权限需要治理。 (https://github.com/pydantic/pydantic-ai/issues/5730)
  - [medium/reliability] GoogleModelSettings cached_content 在 Vertex 上仍发送 system_instruction/tools 导致 400。 (https://github.com/pydantic/pydantic-ai/issues/5671)
- **unique_design_choice**: 用 Pydantic 的类型系统约束 agent 输入输出和依赖。
- **what_it_doesnt_do**: 不提供大而全的可视化 workflow builder。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/pydantic/pydantic-ai
  - https://ai.pydantic.dev
  - https://github.com/pydantic/pydantic-ai/issues/5730
  - https://github.com/pydantic/pydantic-ai/issues/5671

### 090 Mastra

- **category**: 开发框架本身
- **url**: https://github.com/mastra-ai/mastra
- **one_liner**: TypeScript agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 用 TypeScript 构建 agents、workflows、RAG、evals 和部署运行时
- **trigger**: api_call
- **input_modality**: text, api_event, file
- **output_modality**: text, structured_output, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Mastra 工具由 TypeScript tool、workflow 和 integrations 定义，框架没有固定业务工具总数。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Agent, Workflow, Tool, Memory, RAG
- **control_flow.primary**: hybrid
- **control_flow.features**: workflow, tool_calling, memory, evals, typescript
- **memory**: conversation + vector_db + user_defined
- **model_used**: model_agnostic
- **who_uses_it**: TypeScript 开发者 / AI 应用团队
- **killer_use_case**: 用 TS 工程栈构建可部署 agent workflow
- **user_complaints**:
  - [medium/reliability] same-tool parallel suspends always fail on the second resume，并行工具挂起恢复会失败。 (https://github.com/mastra-ai/mastra/issues/16468)
  - [high/safety] Self-hosted Studio requires unsafe-eval CSP，影响自托管安全策略。 (https://github.com/mastra-ai/mastra/issues/16992)
- **unique_design_choice**: 把 agent、workflow、RAG、evals 和部署打包进 TypeScript-native 框架。
- **what_it_doesnt_do**: 不替用户自动选择业务流程和安全边界。
- **confidence**: architecture=high, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/mastra-ai/mastra
  - https://mastra.ai/docs
  - https://github.com/mastra-ai/mastra/issues/16468
  - https://github.com/mastra-ai/mastra/issues/16992

### 091 Qwen-Agent

- **category**: 开发框架本身
- **url**: https://github.com/QwenLM/Qwen-Agent
- **one_liner**: 通义千问 agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/QwenLM/Qwen-Agent/tree/main/qwen_agent
- **task_type**: 用 Qwen 模型构建工具调用、RAG、浏览器和 MCP agent
- **trigger**: api_call
- **input_modality**: text, file, api_event
- **output_modality**: text, tool_call, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Qwen-Agent 支持 function/tool、MCP、RAG 和自定义工具，工具数量由配置决定。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: Assistant, FunctionTool, MCP, RAG, CodeInterpreter
- **control_flow.primary**: react_loop
- **control_flow.features**: tool_calling, mcp, rag, qwen_models, custom_tools
- **memory**: conversation + vector_db + user_defined
- **model_used**: Qwen / 多模型路由
- **who_uses_it**: 中文开发者 / 企业应用团队
- **killer_use_case**: 用通义千问模型快速搭建可工具调用的中文 agent
- **user_complaints**:
  - [medium/reliability] MCP tools 初始化日志 f-string 出现 unmatched '[' SyntaxError。 (https://github.com/QwenLM/Qwen-Agent/issues/768)
  - [medium/safety] AgentID support issue 说明 MCP 和 tool-calling 工作流需要身份标识治理。 (https://github.com/QwenLM/Qwen-Agent/issues/841)
- **unique_design_choice**: 围绕 Qwen 模型生态提供中文友好的工具调用和 MCP 框架。
- **what_it_doesnt_do**: 不是最终用户产品，仍需开发者设计工具和部署。
- **confidence**: architecture=high, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/QwenLM/Qwen-Agent
  - https://qwen.readthedocs.io
  - https://github.com/QwenLM/Qwen-Agent/issues/768
  - https://github.com/QwenLM/Qwen-Agent/issues/841

### 092 XAgent

- **category**: 多 agent 框架
- **url**: https://github.com/OpenBMB/XAgent
- **one_liner**: 面壁智能自治 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/OpenBMB/XAgent/tree/main/assets
- **task_type**: 用规划、工具调用和多步执行完成开放式复杂任务
- **trigger**: user_chat
- **input_modality**: text, file, api_event
- **output_modality**: text, action, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: XAgent 公开资料描述 tool server、planner 和 agent loop；工具数量随 tool server 配置变化。
- **tools.examples**: planner, tool_server, file_tool, web_tool, code_tool
- **control_flow.primary**: plan_then_execute
- **control_flow.features**: planning, tool_server, reflection, multi_step, human_feedback
- **memory**: conversation + file_system + unknown
- **model_used**: 多模型路由
- **who_uses_it**: 中文开发者 / agent 研究者
- **killer_use_case**: 研究中文开源自治 agent 的规划与工具调用
- **user_complaints**:
  - [medium/reliability] 自定义添加的工具无法正确调用，工具扩展稳定性有问题。 (https://github.com/OpenBMB/XAgent/issues/373)
  - [medium/ux] 多台机器 docker compose 出现 mysql 问题，部署复杂。 (https://github.com/OpenBMB/XAgent/issues/402)
- **unique_design_choice**: 早期把 planner、tool server、agent server 拆成可扩展自治系统。
- **what_it_doesnt_do**: 不是面向普通用户的稳定商业产品。
- **confidence**: architecture=medium, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/OpenBMB/XAgent
  - https://github.com/OpenBMB/XAgent/issues/373
  - https://github.com/OpenBMB/XAgent/issues/402

### 093 AgentScope

- **category**: 多 agent 框架
- **url**: https://github.com/agentscope-ai/agentscope
- **one_liner**: 阿里系多 agent 框架
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/agentscope-ai/agentscope/tree/main/src/agentscope
- **task_type**: 构建多 agent 应用、工具调用、消息路由和模拟环境
- **trigger**: api_call
- **input_modality**: text, api_event, file
- **output_modality**: text, action, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: AgentScope 支持 tools、services、agents 和 runtime 扩展，工具数由应用配置决定。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: ReActAgent, Tool, ServiceToolkit, Msg, Pipeline
- **control_flow.primary**: multi_agent
- **control_flow.features**: message_passing, tool_calling, multi_agent, memory, simulation
- **memory**: conversation + short_term_memory + user_defined
- **model_used**: 多模型路由
- **who_uses_it**: 中文开发者 / 研究者
- **killer_use_case**: 用 Python 构建多 agent 对话和工具调用实验
- **user_complaints**:
  - [medium/reliability] tool use not success in ReActAgent，工具调用在 ReActAgent 中失败。 (https://github.com/agentscope-ai/agentscope/issues/1282)
  - [medium/ux] short_term_memory_example 报错 unexpected keyword argument exclude_mark。 (https://github.com/agentscope-ai/agentscope/issues/1405)
- **unique_design_choice**: 强调消息对象和多 agent pipeline，适合中文模型生态实验。
- **what_it_doesnt_do**: 不直接提供最终用户应用。
- **confidence**: architecture=high, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/agentscope-ai/agentscope
  - https://doc.agentscope.io
  - https://github.com/agentscope-ai/agentscope/issues/1282
  - https://github.com/agentscope-ai/agentscope/issues/1405

### 094 DB-GPT

- **category**: 数据分析类
- **url**: https://github.com/eosphoros-ai/DB-GPT
- **one_liner**: 中文数据库 agent 平台
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/eosphoros-ai/DB-GPT/tree/main/packages/dbgpt-core/src/dbgpt/core
- **task_type**: 围绕数据库构建 text-to-SQL、数据应用和 AWEL agent workflow
- **trigger**: api_call / user_chat
- **input_modality**: text, database_schema, file
- **output_modality**: sql, table, chart, text
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: DB-GPT 支持 AWEL、agents、datasources、tools 和 plugins，工具数随数据源和插件变化。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: AWEL, DataSource, SQL_generation, Knowledge, Agent
- **control_flow.primary**: workflow
- **control_flow.features**: text_to_sql, awel, rag, plugins, data_apps
- **memory**: database_schema + vector_db + conversation
- **model_used**: 多模型路由
- **who_uses_it**: 中文数据团队 / 开发者
- **killer_use_case**: 基于企业数据库搭建中文数据问答和分析 agent
- **user_complaints**:
  - [medium/reliability] Awel Agent Resource Knowledge node not work，AWEL agent 节点会失效。 (https://github.com/eosphoros-ai/DB-GPT/issues/2609)
  - [medium/ux] Connect SQL server error，缺少 pymssql 导致 SQL Server 连接失败。 (https://github.com/eosphoros-ai/DB-GPT/issues/2342)
- **unique_design_choice**: 把 text-to-SQL、RAG 和数据应用工作流合并成中文开源数据 agent 平台。
- **what_it_doesnt_do**: 不替用户解决数据库权限、指标口径和生产审计。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/eosphoros-ai/DB-GPT
  - https://docs.dbgpt.site
  - https://github.com/eosphoros-ai/DB-GPT/issues/2609
  - https://github.com/eosphoros-ai/DB-GPT/issues/2342

### 095 Langchain-Chatchat

- **category**: 开发框架本身
- **url**: https://github.com/chatchat-space/Langchain-Chatchat
- **one_liner**: 中文知识库 agent 平台
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/chatchat-space/Langchain-Chatchat/tree/master/libs/chatchat-server/chatchat/server/agent/tools_factory
- **task_type**: 搭建中文知识库问答、RAG、工具调用和本地模型应用
- **trigger**: user_chat / api_call
- **input_modality**: text, file, knowledge_base
- **output_modality**: text, citation, action
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Langchain-Chatchat 集成知识库、模型、tools、OpenAI-compatible API 等能力，工具数随配置变化。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: knowledge_base, RAG, tools, model_worker, OpenAI_API
- **control_flow.primary**: workflow
- **control_flow.features**: rag, local_model, tool_calling, knowledge_base, webui
- **memory**: vector_db + conversation
- **model_used**: 多模型路由 / 本地模型
- **who_uses_it**: 中文开发者 / 企业内部工具团队
- **killer_use_case**: 快速自托管中文知识库问答和工具调用应用
- **user_complaints**:
  - [high/safety] RCE/shell tool exposed without auth，shell 工具未授权暴露存在高风险。 (https://github.com/chatchat-space/Langchain-Chatchat/issues/5475)
  - [high/safety] Knowledge Base Name Path Traversal Vulnerability，知识库名称存在路径穿越漏洞。 (https://github.com/chatchat-space/Langchain-Chatchat/issues/5467)
- **unique_design_choice**: 把中文本地模型、RAG 知识库和 WebUI 自托管打包在一起。
- **what_it_doesnt_do**: 不默认提供企业级权限隔离和安全审计。
- **confidence**: architecture=high, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/chatchat-space/Langchain-Chatchat
  - https://github.com/chatchat-space/Langchain-Chatchat/issues/5475
  - https://github.com/chatchat-space/Langchain-Chatchat/issues/5467

### 096 AutoGPT Classic

- **category**: 个人助理类
- **url**: https://github.com/Significant-Gravitas/AutoGPT
- **one_liner**: 早期自治目标 agent
- **evidence_level**: legacy
- **system_prompt_url**: https://github.com/Significant-Gravitas/AutoGPT/blob/master/AGENTS.md
- **task_type**: 给定目标后自主拆解任务、调用工具、循环执行
- **trigger**: user_chat
- **input_modality**: text
- **output_modality**: text, action, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: AutoGPT 仓库已演化为 platform，classic 自治循环工具随版本变化；不再有单一固定工具数。
- **tools.examples**: task_queue, browser, file_write, command_execution, memory
- **control_flow.primary**: react_loop
- **control_flow.features**: autonomous_loop, task_decomposition, memory, tool_use, goal_constraints
- **memory**: vector_db + conversation + file_system
- **model_used**: gpt-4 / 多模型路由
- **who_uses_it**: 开发者 / agent 爱好者
- **killer_use_case**: 体验早期给目标后让 agent 自主循环的范式
- **user_complaints**:
  - [high/reliability] HN Auto-GPT production pitfalls 讨论指出早期自治 agent 容易空转、成本高且不可控。 (https://news.ycombinator.com/item?id=35562821)
  - [high/safety] GitHub issue 要求 enforceable goal constraints，包括 delegation scope、spend limits 和 time caps。 (https://github.com/Significant-Gravitas/AutoGPT/issues/12700)
- **unique_design_choice**: 把目标驱动自治循环推到大众视野，成为后续 agent 原型的共同参照。
- **what_it_doesnt_do**: classic 形态没有成为可靠的无人值守生产助理。
- **confidence**: architecture=medium, complaints=high, unique_design=high
- **sources**:
  - https://github.com/Significant-Gravitas/AutoGPT
  - https://news.ycombinator.com/item?id=35413054
  - https://news.ycombinator.com/item?id=35562821
  - https://github.com/Significant-Gravitas/AutoGPT/issues/12700

### 097 SuperAGI

- **category**: 开发框架本身
- **url**: https://github.com/TransformerOptimus/SuperAGI
- **one_liner**: 早期自治 agent 平台
- **evidence_level**: legacy
- **system_prompt_url**: https://github.com/TransformerOptimus/SuperAGI/blob/main/superagi/agent/prompts/superagi.txt
- **task_type**: 创建、运行和监控多个自治 agent、工具和任务队列
- **trigger**: user_chat / scheduled
- **input_modality**: text, file, api_event
- **output_modality**: text, action, file
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: SuperAGI 有 marketplace/toolkits/custom tools，工具数量随安装和配置变化。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: agent_prompt, task_queue, toolkit, memory, scheduler
- **control_flow.primary**: react_loop
- **control_flow.features**: autonomous_loop, task_queue, tool_marketplace, gui, scheduler
- **memory**: vector_db + conversation + file_system
- **model_used**: 多模型路由
- **who_uses_it**: 开发者 / agent 早期采用者
- **killer_use_case**: 用 GUI 创建早期 AutoGPT 式 agent 并挂载工具
- **user_complaints**:
  - [medium/ux] Error new installation，新安装流程会报错。 (https://github.com/TransformerOptimus/SuperAGI/issues/1373)
  - [medium/reliability] ThinkingTool vector similarity query blob size mismatch，记忆/向量查询会失败。 (https://github.com/TransformerOptimus/SuperAGI/issues/1292)
- **unique_design_choice**: 把早期自治 agent 做成带 GUI、marketplace 和任务队列的平台。
- **what_it_doesnt_do**: 没有保持为主流、活跃的现代 agent 平台。
- **confidence**: architecture=medium, complaints=high, unique_design=medium
- **sources**:
  - https://github.com/TransformerOptimus/SuperAGI
  - https://github.com/TransformerOptimus/SuperAGI/blob/main/superagi/agent/prompts/superagi.txt
  - https://github.com/TransformerOptimus/SuperAGI/issues/1373
  - https://github.com/TransformerOptimus/SuperAGI/issues/1292

### 098 Continue

- **category**: 编程类
- **url**: https://github.com/continuedev/continue
- **one_liner**: 开源 IDE 编程助理
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: https://github.com/continuedev/continue/blob/main/core/llm/defaultSystemMessages.ts
- **task_type**: 在 IDE 中提供聊天、代码补全、编辑、上下文检索和工具调用
- **trigger**: user_chat / hotkey
- **input_modality**: text, codebase, file
- **output_modality**: text, code_diff, code_completion
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: Continue 支持上下文 providers、tools、MCP 和自定义 slash commands，工具数由配置决定。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: codebase_context, edit, autocomplete, MCP, slash_command
- **control_flow.primary**: hybrid
- **control_flow.features**: ide_context, autocomplete, chat, mcp, rules
- **memory**: conversation + codebase_context
- **model_used**: 多模型路由
- **who_uses_it**: 开发者
- **killer_use_case**: 在 VS Code/JetBrains 中自托管或自选模型做编码助手
- **user_complaints**:
  - [medium/reliability] MCP restarts breaks communication，MCP 重启会破坏通信。 (https://github.com/continuedev/continue/issues/12431)
  - [medium/capability] Continue fails to recognize tools and prompts from mcp server。 (https://github.com/continuedev/continue/issues/8258)
- **unique_design_choice**: 把 IDE AI 助手做成开源、模型可替换、配置文件驱动。
- **what_it_doesnt_do**: 不默认提供完全自治的云端软件工程任务执行。
- **confidence**: architecture=high, complaints=high, unique_design=high
- **sources**:
  - https://github.com/continuedev/continue
  - https://docs.continue.dev
  - https://github.com/continuedev/continue/blob/main/core/llm/defaultSystemMessages.ts
  - https://github.com/continuedev/continue/issues/12431
  - https://github.com/continuedev/continue/issues/8258

### 099 v0

- **category**: 编程类
- **url**: https://v0.dev
- **one_liner**: UI 生成与应用构建 agent
- **evidence_level**: leaked
- **system_prompt_url**: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/v0%20Prompts%20and%20Tools/Prompt.txt
- **task_type**: 根据自然语言生成 UI、读写项目文件、搜索代码并预览应用
- **trigger**: user_chat
- **input_modality**: text, image, file, codebase
- **output_modality**: code, code_diff, text, running_app
- **tools.built_in_count**: 10
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: x1xhlol 泄露的 v0 Tools.json 中统计到 10 个工具；外部 integration 数量不固定。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: FetchFromWeb, ReadFile, SearchRepo, InspectSite, TodoManager
- **control_flow.primary**: hybrid
- **control_flow.features**: ui_generation, repo_search, file_reading, web_fetch, preview
- **memory**: conversation + project_context
- **model_used**: 多模型路由 / unknown
- **who_uses_it**: 前端开发者 / 设计师 / 产品团队
- **killer_use_case**: 把界面描述或截图转成可运行 React/Next.js 代码
- **user_complaints**:
  - [medium/safety] HN reverse engineered v0.dev prompt 讨论提示词泄露和产品可复制性问题。 (https://news.ycombinator.com/item?id=39096128)
  - [medium/capability] HN 讨论 v0.dev 如何构建时指出生成 UI 仍需要工程师处理状态、数据和产品逻辑。 (https://news.ycombinator.com/item?id=37614322)
- **unique_design_choice**: 极端聚焦 UI/app 生成，把输出绑定到 Vercel/React 生态。
- **what_it_doesnt_do**: 不覆盖完整后端、产品需求和生产运维。
- **confidence**: architecture=medium, complaints=medium, unique_design=high
- **sources**:
  - https://v0.dev
  - https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/blob/main/v0%20Prompts%20and%20Tools/Tools.json
  - https://news.ycombinator.com/item?id=39096128
  - https://news.ycombinator.com/item?id=37614322

### 100 MultiOn Agent Q

- **category**: 浏览器/操作系统操作类
- **url**: https://www.multion.ai
- **one_liner**: 网页任务自动化 agent
- **evidence_level**: primary_sources_ok
- **system_prompt_url**: unknown
- **task_type**: 在网页中执行多步任务，并用 Agent Q 研究改进自我纠错和搜索
- **trigger**: user_chat / api_call
- **input_modality**: text, browser_state, screenshot
- **output_modality**: action, text, structured_output
- **tools.built_in_count**: -1
- **tools.mcp_or_plugin_count**: 0
- **tools.count_source**: MultiOn/Agent Q 公开资料描述浏览器动作、规划和自我纠错研究，但未公开稳定工具数量。本库不把用户动态配置或未披露的外部插件数计入 mcp_or_plugin_count，按 0 记录。
- **tools.examples**: browser_navigate, click, type, search, self_correction
- **control_flow.primary**: hybrid
- **control_flow.features**: planning, browser_control, self_correction, search, reflection
- **memory**: conversation + browser_state
- **model_used**: unknown
- **who_uses_it**: 开发者 / 自动化研究者
- **killer_use_case**: 让 agent 在网站上自主完成搜索、购买、填写等任务
- **user_complaints**:
  - [medium/reliability] HN Agent Q 讨论认为网页 agent 研究突破离真实网站高可靠执行仍有距离。 (https://news.ycombinator.com/item?id=41252306)
  - [medium/capability] HN 讨论 MultiOn autonomous agent 时关注动作失败、网站变化和人工接管问题。 (https://news.ycombinator.com/item?id=41255843)
- **unique_design_choice**: 把网页操作 agent 和 Agent Q 自我改进研究绑定。
- **what_it_doesnt_do**: 不保证能稳定通过登录、验证码或动态复杂网站。
- **confidence**: architecture=low, complaints=medium, unique_design=medium
- **sources**:
  - https://www.multion.ai
  - https://news.ycombinator.com/item?id=41252306
  - https://news.ycombinator.com/item?id=41255843
