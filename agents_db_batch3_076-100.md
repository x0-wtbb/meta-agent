# Agents DB Batch 3: 076-100

生成时间：2026-05-31 20:18:50 +0800

## 横向速览

| ID | Name | Category | Evidence | Control Flow | Built-in Tools | MCP/Plugin | Memory | Arch Conf | Compl Conf | URL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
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
