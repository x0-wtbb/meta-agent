# Clustering Consensus

推荐 k = **13**。

说明：raw hierarchical candidate cuts 已按 k=8/10/12/15 输出到两个 YAML。没有任何 raw cut 同时满足“最大簇 <=20、最小簇 >=4”：A 方法在 k=15 时最大簇合格但仍有 2-case 小叶子；BGE embedding 方法因约束文本里大量共享“agent 必须/不能/需要”等句式，形成一个很大的通用语义簇。这里的推荐 k=13 是在 A 的 tag 结构、B 的语义近邻和人工设计模式目标之间做的 consensus cut。

## Cross-Method Fit

| k | ARI | NMI | A sizes | B sizes |
|---:|---:|---:|---|---|
| 8 | -0.0071 | 0.183 | [29, 18, 17, 9, 9, 9, 7, 2] | [86, 3, 3, 2, 2, 2, 1, 1] |
| 10 | 0.0623 | 0.3671 | [23, 18, 9, 9, 9, 9, 8, 7, 6, 2] | [70, 13, 3, 3, 3, 2, 2, 2, 1, 1] |
| 12 | 0.1189 | 0.4571 | [18, 16, 9, 9, 9, 8, 7, 7, 7, 6, 2, 2] | [61, 13, 6, 3, 3, 3, 3, 2, 2, 2, 1, 1] |
| 15 | 0.1016 | 0.4983 | [16, 15, 9, 8, 7, 7, 7, 6, 6, 5, 4, 3, 3, 2, 2] | [57, 8, 6, 5, 3, 3, 3, 3, 2, 2, 2, 2, 2, 1, 1] |

## Recommended Clusters

### 1. 本地代码协作与 IDE/CLI 上下文 (6)

共性：existing_workflow, reliability, user_group, context_management, cost_pressure, action_safety。

成员：001 Cursor；002 Claude Code；003 Aider；004 Cline；044 Phind；098 Continue。

category mix: {'编程类': 5, '研究/搜索类': 1}

control_flow mix: {'hybrid': 3, 'react_loop': 2, 'plan_then_execute': 1}

### 2. 云端/浏览器应用生成与 PR 交付 (7)

共性：reliability, scope_limit, software_engineering, installation_friction, capability_gap, safety。

成员：024 ChatDev；027 Devin；028 Replit Agent；029 Bolt.new；030 OpenHands；062 MetaGPT；099 v0。

category mix: {'编程类': 5, '多 agent 框架': 2}

control_flow mix: {'hybrid': 4, 'multi_agent': 2, 'react_loop': 1}

### 3. 无 API 浏览器与 GUI 操作代理 (10)

共性：browser_reliability, reliability, browser_automation, anti_automation, browser_infra, scope_limit。

成员：005 Browser Use；006 Skyvern；023 智谱 AutoGLM；026 Adept ACT-1；031 OpenAI Operator；032 Anthropic Computer Use API；033 Stagehand；034 Anchor Browser；076 LaVague；100 MultiOn Agent Q。

category mix: {'浏览器/操作系统操作类': 10}

control_flow mix: {'react_loop': 6, 'workflow': 3, 'hybrid': 1}

### 4. 客服流水线与人工升级 (8)

共性：customer_support, reliability, action_integration, handoff, knowledge_quality, ux_friction。

成员：008 Intercom Fin；009 Decagon；035 Sierra；036 Ada AI Agent；037 Zendesk AI Agents；038 Forethought AI Agent；077 Cresta AI Agent；078 Kustomer AI Agents。

category mix: {'客服/对话类': 8}

control_flow mix: {'workflow': 8}

### 5. 研究检索、证据综合与引用核查 (8)

共性：reliability, citations, research, retrieval_quality, fact_checking, scope_limit。

成员：011 Perplexity；012 GPT Researcher；013 STORM；043 Genspark；045 SciSpace Copilot；051 Elicit；052 Consensus；053 You.com。

category mix: {'研究/搜索类': 8}

control_flow mix: {'plan_then_execute': 5, 'multi_agent': 2, 'workflow': 1}

### 6. RAG/知识库与低代码应用平台 (6)

共性：reliability, rag, extensibility, workflow, action_safety, self_hosting。

成员：018 Dify；019 Coze / 扣子；040 Notion AI；086 LlamaIndex；087 Haystack；095 Langchain-Chatchat。

category mix: {'开发框架本身': 5, '个人助理类': 1}

control_flow mix: {'workflow': 5, 'hybrid': 1}

### 7. 写作与营销内容控制流 (6)

共性：scope_limit, differentiation, content_quality, human_review, cost_pressure, marketing_workflow。

成员：014 Jasper Agents；046 Lex；047 Sudowrite；054 HyperWrite；055 Copy.ai GTM AI；056 Anyword。

category mix: {'写作/内容类': 6}

control_flow mix: {'workflow': 5, 'hybrid': 1}

### 8. 数据分析、Text-to-SQL 与 BI 工作台 (7)

共性：scope_limit, data_governance, reliability, text_to_sql, data_analysis, permission_boundary。

成员：015 PandasAI；048 Julius；057 Hex Magic AI；058 Vanna；059 Defog.ai；060 Outerbase EZQL；094 DB-GPT。

category mix: {'数据分析类': 7}

control_flow mix: {'workflow': 5, 'react_loop': 2}

### 9. 多 agent 与工具编排框架 (12)

共性：developer_framework, reliability, framework_boundary, multi_agent, action_safety, user_defined_tools。

成员：016 CrewAI；017 AutoGen；049 LangGraph；061 OpenAI Swarm；063 CAMEL-AI；064 Agno；088 Semantic Kernel；089 PydanticAI；090 Mastra；091 Qwen-Agent；092 XAgent；093 AgentScope。

category mix: {'多 agent 框架': 8, '开发框架本身': 4}

control_flow mix: {'multi_agent': 5, 'hybrid': 3, 'react_loop': 2, 'workflow': 1, 'plan_then_execute': 1}

### 10. 早期自治循环与通用任务沙箱 (5)

共性：reliability, tool_surface, autonomous_loop, memory_management, product_maturity, scope_limit。

成员：007 Manus；020 AgentGPT；025 BabyAGI；096 AutoGPT Classic；097 SuperAGI。

category mix: {'个人助理类': 3, '浏览器/操作系统操作类': 1, '开发框架本身': 1}

control_flow mix: {'react_loop': 4, 'plan_then_execute': 1}

### 11. 高风险专业判断辅助 (8)

共性：reliability, professional_review, human_review, high_stakes_domain, domain_context, legal_domain。

成员：021 Harvey；050 CoCounsel；065 Spellbook；066 Hippocratic AI；067 Glass Health；070 Mercor；072 Numeric AI；073 Pry Financial。

category mix: {'垂直行业类': 8}

control_flow mix: {'workflow': 7, 'plan_then_execute': 1}

### 12. 销售、招聘与地产运营动作代理 (7)

共性：reliability, crm_integration, ux_friction, scope_limit, data_quality, sales_workflow。

成员：010 Lindy；022 Claygent / Clay；068 11x.ai Alice；069 Artisan Ava；071 Paradox Olivia；074 EliseAI；075 Structurely。

category mix: {'垂直行业类': 6, '个人助理类': 1}

control_flow mix: {'workflow': 7}

### 13. 消费陪伴、可穿戴与实时创意角色 (10)

共性：reliability, scope_limit, user_group, voice_agent, business_continuity, safety。

成员：039 Rabbit R1；041 Limitless；042 Inflection Pi；079 Humane AI Pin；080 Character.AI；081 Replika；082 AI Dungeon；083 Inworld AI；084 Convai；085 Suno。

category mix: {'游戏/创意类': 6, '个人助理类': 4}

control_flow mix: {'react_loop': 6, 'hybrid': 2, 'workflow': 2}

## Category != Design Pattern

### 哪些 category 跨多个簇

- **个人助理类**: 4 个设计簇：销售、招聘与地产运营动作代理；早期自治循环与通用任务沙箱；消费陪伴、可穿戴与实时创意角色；RAG/知识库与低代码应用平台
- **开发框架本身**: 3 个设计簇：RAG/知识库与低代码应用平台；多 agent 与工具编排框架；早期自治循环与通用任务沙箱
- **垂直行业类**: 2 个设计簇：高风险专业判断辅助；销售、招聘与地产运营动作代理
- **多 agent 框架**: 2 个设计簇：多 agent 与工具编排框架；云端/浏览器应用生成与 PR 交付
- **浏览器/操作系统操作类**: 2 个设计簇：无 API 浏览器与 GUI 操作代理；早期自治循环与通用任务沙箱
- **研究/搜索类**: 2 个设计簇：研究检索、证据综合与引用核查；本地代码协作与 IDE/CLI 上下文
- **编程类**: 2 个设计簇：本地代码协作与 IDE/CLI 上下文；云端/浏览器应用生成与 PR 交付

### 哪些不同 category 落到同一簇

- **本地代码协作与 IDE/CLI 上下文**: 编程类×5，研究/搜索类×1
- **云端/浏览器应用生成与 PR 交付**: 编程类×5，多 agent 框架×2
- **RAG/知识库与低代码应用平台**: 开发框架本身×5，个人助理类×1
- **多 agent 与工具编排框架**: 多 agent 框架×8，开发框架本身×4
- **早期自治循环与通用任务沙箱**: 个人助理类×3，浏览器/操作系统操作类×1，开发框架本身×1
- **销售、招聘与地产运营动作代理**: 垂直行业类×6，个人助理类×1
- **消费陪伴、可穿戴与实时创意角色**: 游戏/创意类×6，个人助理类×4

## Edge Notes

- `007 Manus` 被放入“早期自治循环与通用任务沙箱”，而不是浏览器/OS 类，因为它的关键约束是开放任务沙箱、长任务稳定性和交付物复核。
- `040 Notion AI` 被放入 RAG/知识库平台簇，而不是个人助理簇，因为它的关键约束是 workspace-scoped tools、权限边界和知识库对象。
- `094 DB-GPT` 被放入数据/SQL 簇，而不是框架簇，因为 text-to-SQL、数据源连接、指标口径和审计约束更主导。
- `099 v0` 被放入云端/浏览器应用生成簇，而不是本地代码协作簇，因为它的关键约束是 UI/app 生成、预览和 React/Vercel 生态。