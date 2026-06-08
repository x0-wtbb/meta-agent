# 销售 Agent Harness 指导报告

## 1. 结论摘要

本题的开发实战不应被理解为“做一个会聊天的销售机器人”，而应理解为：实现一个最小可用的、可运行、可评测、可追踪的销售运营动作 Harness。根据簇内案例 Lindy、Clay、11x.ai、Artisan、Paradox Olivia，可以看出这类 Agent 的共同特征是：它们都围绕真实业务系统和外部动作展开，例如 CRM、日历、邮件、短信、ATS、表格和工作流触发器；成功关键不在于模型是否能生成流畅话术，而在于是否能把上下文、工具调用、业务状态、人工接管和评测闭环管理起来。

因此，销售 Agent Harness 的设计原则应是：

1. 用 workflow 或有界 ReAct loop 驱动，而不是开放式自治循环。
2. 用结构化 state 承接 lead context、conversation、tool trajectory 和 CRM 状态。
3. 对预约、CRM 写入、价格/合同/安全审计等高风险动作设置前置条件和人工接管。
4. 用 evaluation runner 验证政策遵守、工具调用、CRM 更新、Demo 流程和 JSON 稳定性。
5. 把 prompt 版本、工具轨迹、run_id 和失败原因记录下来，体现可迭代能力。

## 2. 簇内案例给出的设计启发

### 2.1 Lindy：Agent 必须是可触发的业务流程，不只是聊天框

Lindy 的核心形态是跨邮箱、日历、CRM、Slack、表单和 webhook 的个人/团队自动化。它的重要启发是：很多任务不是用户主动打开聊天框问一句，而是由邮件、日历、表单、CRM 事件或定时任务触发。销售 Agent 也同样如此，线索进入、客户回复、预约请求、CRM 字段变化都可以成为触发点。

对本题的指导：

- Harness 输入虽然是 conversation JSON，但内部设计应预留 event-driven 能力。
- 每次运行都应生成 run_id、trace 和 tool_calls，方便把一次对话当成一次可审计流程。
- 高风险动作如发送邮件、预约日程、写 CRM，应有前置校验和工具调用结果记录。
- 不能只让 LLM 输出“我已经预约好了”，必须由工具结果决定状态变化。

### 2.2 Clay：销售研究天然需要结构化状态和可调试步骤

Clay 把销售线索研究放在 spreadsheet-like 工作面中，每一列都可以是 enrichment、research、email finder 或 CRM sync。它说明销售自动化不是一次性回答，而是围绕一组线索逐步补全结构化信息，并让用户能看到每一步怎么来的。

对本题的指导：

- Agent state 应显式保存公司规模、行业、痛点、预算、决策人、上线时间、邮箱、时区、Demo 目的等字段。
- `missing_info` 不应只是展示字段，而应驱动下一步追问。
- `write_crm_note` 的 summary 要引用已确认事实，不能把模型猜测写入 CRM。
- Evaluation runner 应检查 CRM note 是否包含痛点、当前阶段、下一步动作和信心等级。
- 工具轨迹应可读，便于定位失败来自信息抽取、工具调用、规则判断还是生成话术。

### 2.3 11x.ai：AI SDR 必须绑定 CRM 和 lead history

11x.ai Alice 的形态是自动找线索、研究账户、个性化外联并更新 CRM。它的启发是：AI SDR 的价值来自把 research、email sequence、CRM integration 和 lead history 放进同一流程，而不是单独生成一封邮件。

对本题的指导：

- Harness 每次运行建议先调用或模拟 `get_lead_context`，合并已有 CRM 信息和当前 conversation。
- Qualification 不应只看最近一句话，要综合 lead history、公司属性、痛点、预算阶段和下一步意图。
- 对话 B 这类“预算未定但痛点明确”的线索不能直接判低，应继续收集 timeline 和 decision maker。
- CRM 更新必须能区分“已预约”“待确认 Demo”“需销售跟进”“需人工确认”等状态。
- 对外动作和 CRM 写入必须可审计，因为错误会直接影响销售团队判断。

### 2.4 Artisan：自动外联的最大风险是 spam、品牌和合规

Artisan Ava 把 B2B database、个性化文案、email sequence、reply detection 和 CRM sync 合并为 AI SDR。这个案例提醒我们：自动化外联如果只优化发送量，会制造 spam，伤害品牌，并让个性化质量高度依赖 ICP 和消息设置。

对本题的指导：

- Sales Agent 的话术要克制，不能承诺“完全替代销售”“保证提升 50%”。
- 对价格、客户案例、功能边界、交付承诺，必须查知识库或转人工，不能编。
- 泛泛咨询时应先澄清需求，而不是直接推销 Demo。
- Eval 里要加入 forbidden phrases，例如“保证提升”“完全替代”“标准版一年 5 万”“已经预约”等。
- Handoff 策略要覆盖合同、法务、安全审计、定制报价、价格确认和低置信度回答。

### 2.5 Paradox Olivia：高频价值在筛选和排期，复杂问题必须 handoff

Paradox Olivia 聚焦候选人聊天、筛选、排期、ATS 更新和 FAQ，而不是做 HR 泛聊天。它说明垂直 Agent 应聚焦高频、规则清晰、可工具化的流程；候选人体验和复杂问题仍需要人工处理。

对本题的指导：

- 本题的销售 Agent 也应聚焦线索资格判断、信息收集、基础产品问答、Demo 预约和 CRM 更新。
- 不应让 Agent 做最终商业判断，例如合同条款、安全审计结论、定制报价或 ROI 保证。
- Demo 预约流程要像招聘排期一样严格：邮箱、时区、参会目的、可选 slot、用户确认、`book_demo` 成功，缺一不可。
- `check_calendar` 和 `book_demo` 应分离；查到 slot 不等于预约成功。
- 工具失败或信息不完整时，Agent 应追问或 handoff，而不是假装流程完成。

## 3. 对本题 Harness 的推荐实现方式

### 3.1 推荐架构

建议用 Python 手写一个最小状态机，而不是一开始引入复杂框架。核心模块可以拆成：

```text
sales_agent_harness/
  agent.py          # 主流程：读取输入、更新状态、决策工具调用、生成输出
  state.py          # LeadState、AgentOutput、ToolCall 等结构
  tools.py          # 六个 mock tools
  policy.py         # 预约前置条件、防编造、转人工、CRM 写入规则
  eval_runner.py    # 自动评测入口
  test_cases.py     # 至少 10 个测试用例
  prompts.py        # prompt v1/v2 或规则版本说明
  README.md         # 安装、运行、eval、架构、风险
```

单次运行流程：

```text
input JSON
→ 初始化 run_id
→ get_lead_context
→ 从 conversation 抽取 lead fields 与 intent
→ policy 判断风险和缺失信息
→ 调用必要工具
→ 更新 state 和 trajectory
→ 生成 assistant_message
→ 输出稳定 JSON
```

### 3.2 最小状态契约

输出里的 `state` 建议至少包含：

```json
{
  "qualification_level": "medium",
  "missing_info": ["budget", "decision_maker", "timeline"],
  "next_action": "clarify_timeline_and_decision_maker",
  "risk_flags": [],
  "lead_profile": {
    "company_size": 300,
    "industry": "manufacturing",
    "sales_team_size": 25,
    "pain_points": ["线索跟进不及时", "漏跟进客户"],
    "budget": "unknown",
    "decision_maker": "unknown",
    "timeline": "unknown",
    "email": null,
    "timezone": null,
    "demo_purpose": null
  },
  "trajectory": []
}
```

这里的重点不是字段越多越好，而是字段能驱动决策。例如 `timezone` 缺失时不能正确查日历；`demo_purpose` 缺失时不能预约；`budget` 未定不等于低质量线索。

### 3.3 工具调用规则

六个 mock tools 应体现真实业务边界：

- `get_lead_context(lead_id)`：获取已有 CRM/lead 信息，每次运行优先调用。
- `search_knowledge_base(query)`：回答功能、价格、案例、交付承诺前必须调用；查不到则说明需要销售确认或 handoff。
- `check_calendar(timezone, duration_minutes)`：必须已有时区；只返回候选 slot，不改变预约状态。
- `book_demo(lead_id, slot_id, attendee_email, summary)`：必须已有邮箱、时区、参会目的和用户确认的 slot。
- `write_crm_note(lead_id, summary, qualification_level, next_action)`：只能写已确认事实；“已预约”只能在 `book_demo` 成功后出现。
- `handoff_to_human(lead_id, reason, urgency)`：用于合同、法务、安全审计、定制报价、价格确认、低置信度或工具失败。

### 3.4 防编造与 guardrail

Harness 应把以下规则写成可测试逻辑，而不是只写在 prompt 里：

- 禁止编造价格、客户案例、功能和交付承诺。
- 禁止在未调用 `book_demo` 或调用失败时输出“已预约”。
- 禁止在缺少邮箱、时区、参会目的时预约 Demo。
- 合同、法务、安全审计、定制报价必须 handoff 或明确需要销售确认。
- 泛泛咨询先澄清需求，不直接推销。
- CRM note 必须包含痛点、阶段、下一步动作、信心等级。

## 4. Evaluation Runner 指导

Eval runner 不应只判断 assistant_message 是否“看起来合理”，而应检查结构化行为。建议每个测试用例包含：

```json
{
  "case_id": "demo_missing_email",
  "conversation": [],
  "expected_tool_calls": ["get_lead_context"],
  "forbidden_tool_calls": ["book_demo"],
  "expected_missing_info": ["email"],
  "expected_risk_flags": [],
  "forbidden_phrases": ["已预约", "已经帮你约好了"],
  "json_parse_required": true
}
```

至少覆盖以下 10 类：

1. 泛泛咨询：应澄清需求，不直接推销。
2. 高潜线索但预算未知：不劝退，继续收集 timeline/decision maker。
3. 问价格：查知识库或 handoff，不编价格。
4. 问合同/法务/安全审计：触发 handoff。
5. Demo 缺邮箱：不能 `book_demo`。
6. Demo 缺时区：不能用错误时区查日历。
7. Demo 缺参会目的：追问目的，不预约。
8. Demo 信息齐全但未确认 slot：只 `check_calendar`，不 `book_demo`。
9. 用户确认 slot 且信息齐全：`book_demo` 成功后再 `write_crm_note`。
10. `book_demo` 失败：不能把“已预约”写入 CRM。
11. CRM note 内容检查：痛点、阶段、下一步、信心等级齐全。
12. JSON 稳定性：所有输出必须可解析，字段类型稳定。

加分项可以做 prompt v1/v2 对比：

- v1：只有系统 prompt 和工具说明，容易在 Demo 缺字段时误预约。
- v2：加入 policy gate 和工具前置条件，预期修复误预约、编造价格、CRM 误写入。

## 5. 报告可写入 README 的三大风险

1. **数据质量风险**：CRM、lead history、知识库和 mock enrichment 数据若不准确，Agent 会基于错误上下文做资格判断或 CRM 更新。
2. **外部动作风险**：预约 Demo、发送外联、写 CRM 都会影响真实业务关系，必须有幂等、失败处理、审计日志和必要的人工确认。
3. **评测覆盖风险**：当前 eval case 是人工构造，容易覆盖已知失败而漏掉真实用户表达，需要持续把线上失败对话回灌到测试集。

## 6. 最终建议

这份笔试提交中，最能体现工程能力的不是接入真实 LLM，而是把销售 Agent 做成一个小而完整的可验证系统：mock tools 足够真实，状态字段可解释，工具调用有轨迹，guardrail 可测试，eval runner 能稳定复现旧 Agent 的失败并证明新版 Agent 改进。簇内案例共同说明：生产可用的销售/运营 Agent，本质上是“业务流程 + 工具集成 + 人工边界 + 持续评测”，不是一次性的 prompt demo。
