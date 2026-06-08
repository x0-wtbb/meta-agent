# Agents DB Batch 2: 051-075

生成时间：2026-05-31 20:18:50 +0800

## 横向速览

| ID | Name | Category | Evidence | Control Flow | Built-in Tools | MCP/Plugin | Memory | Arch Conf | Compl Conf | URL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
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

## 完整条目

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
