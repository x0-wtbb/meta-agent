# Meta-Agent Landscape

Checked on 2026-06-02 with GitHub metadata plus README/source-file inspection through the GitHub API. Stars are current at lookup time.

## Project Inventory

```yaml
projects:
  - repo: https://github.com/sentient-agi/ROMA
    stars: 5068
    positioning_claim: "Recursive Open Meta-Agents; framework for hierarchical high-performance multi-agent systems."
    actual_capability: "Recursive plan-execute-aggregate-verifier framework with config profiles, modules, toolkits, CLI/API, benchmarks, and storage/runtime integrations."
    input_type: "complex task plus framework configuration/profile"
    output_type: "recursive task decomposition, subtasks, executor results, aggregated answer"
    knowledge_source: "framework modules, paper/benchmarks, user-provided tools and configs"
    has_anti_patterns: false
    has_real_case_db: false
    is_opinionated: "medium; strong architectural view around recursive hierarchy, less product-pattern judgment"

  - repo: https://github.com/DannyMac180/meta-agent
    stars: 416
    positioning_claim: "Agent that uses OpenAI Agents SDK / Mastra platform to generate new agents."
    actual_capability: "Guided interview, schema validation, templates, project scaffolding, runner service, queue/database/object storage, multi-tenant web app."
    input_type: "natural-language goal plus guided spec/interview"
    output_type: "deployable Mastra agent project/spec/artifact"
    knowledge_source: "built-in templates and JSON schemas"
    has_anti_patterns: false
    has_real_case_db: false
    is_opinionated: "low-to-medium; template and validation driven"

  - repo: https://github.com/aakriti1318/multi-agent-generator
    stars: 194
    positioning_claim: "Low-code/no-code library transforming plain English into configured multi-agent AI teams."
    actual_capability: "Generates code/configs for CrewAI, CrewAI Flow, LangGraph, Agno, ReAct; includes tool generation, orchestration patterns, tests/evaluation."
    input_type: "plain-English team/task description"
    output_type: "Python code, JSON config, multi-agent framework scaffold"
    knowledge_source: "framework templates, built-in tool categories, orchestration pattern catalog"
    has_anti_patterns: false
    has_real_case_db: false
    is_opinionated: "medium; opinionated toward supported frameworks and orchestration patterns"

  - repo: https://github.com/ruslanmv/agent-generator
    stars: 6
    positioning_claim: "Type a sentence, ship a multi-agent project as code/container/desktop/Android app."
    actual_capability: "CLI and platform for generating multi-agent projects across CrewAI, LangGraph, WatsonX Orchestrate, CrewAI Flow, ReAct; includes marketplace, backend/frontend, verification surfaces."
    input_type: "plain-English project requirement"
    output_type: "project scaffold, Python/YAML, app/platform artifacts"
    knowledge_source: "framework templates, marketplace/catalog, built-in wizard"
    has_anti_patterns: false
    has_real_case_db: false
    is_opinionated: "medium; productized generator rather than architectural critic"

  - repo: https://github.com/Hainrixz/the-architect
    stars: 275
    positioning_claim: "Claude Code meta-agent that designs complete software blueprints."
    actual_capability: "Claude Code-oriented workflow that asks discovery questions, classifies project archetype, selects stack, and emits a detailed Markdown blueprint."
    input_type: "natural-language software idea plus interview answers"
    output_type: "self-contained Markdown blueprint for Claude Code to build"
    knowledge_source: "archetype docs, building-block docs, blueprint template, skills registry"
    has_anti_patterns: "partial; has best-practice constraints, not a formal anti-pattern DB"
    has_real_case_db: false
    is_opinionated: "medium-high; recommends stacks and blueprint structure"

  - repo: https://github.com/appautomaton/agent-designer
    stars: 117
    positioning_claim: "Portable skills workspace for Claude Code, Codex, and Gemini."
    actual_capability: "Reusable skill definitions and bridge scripts for cross-agent collaboration, issue-driven plans, session continuity, and structured workflows."
    input_type: "project goal or issue workflow request"
    output_type: "plans, Issue CSV, delegated agent runs, reusable skills"
    knowledge_source: "skill files, workflow templates, shell bridge scripts"
    has_anti_patterns: "partial; includes prompt anti-pattern references in Codex skill resources"
    has_real_case_db: false
    is_opinionated: "medium; workflow-first and progressive-disclosure oriented"

  - repo: https://github.com/shreyas-lyzr/agent-designer
    stars: 1
    positioning_claim: "Meta-agent for designing AI agent action spaces based on lessons from building Claude Code."
    actual_capability: "Agent spec, rules, and skills for tool design, tool audit, elicitation design, progressive disclosure, and search-interface design."
    input_type: "developer's target agent goal/environment"
    output_type: "action-space advice, tool schemas, audit recommendations"
    knowledge_source: "design principles and Claude Code-inspired lessons"
    has_anti_patterns: "yes, at tool-design level; e.g. mixed-responsibility tools, too many tools, prompt stuffing"
    has_real_case_db: false
    is_opinionated: "high; explicitly says fewer tools, better tools, read the outputs"

  - repo: https://github.com/fltman/agent-builder
    stars: 5
    positioning_claim: "Meta-agent for creating Claude Code agents from PDF documentation."
    actual_capability: "Workflow/templates for splitting PDFs, extracting text, optimizing Markdown, and generating a specialist Claude Code agent plus skill."
    input_type: "PDF documentation folder"
    output_type: "specialist agent prompt, skill, Markdown docs, templates"
    knowledge_source: "user-provided PDFs transformed into Markdown"
    has_anti_patterns: "partial; workflow includes fluff-removal and substance-preservation rules"
    has_real_case_db: false
    is_opinionated: "medium; strong document-to-agent workflow, narrow domain"

  - repo: https://github.com/slowman2084/meta-agent
    stars: 5
    positioning_claim: "Agent evolution toolkit for small teams; define ideal state, tests, rubrics, and optimize prompts."
    actual_capability: "Meta skills/subagents for ideal-state definition, prompt engineering, testcase generation, rubric generation, eval judging, iteration, retrospective, status/context tools."
    input_type: "ideal-state description, prompt draft, testcases, or LLM conversation"
    output_type: "production prompt, testcase set, atomic rubric, optimized agent artifacts"
    knowledge_source: "user-provided ideal state plus generated tests/rubrics/learnings"
    has_anti_patterns: "partial; calibration/debug/retrospective flows, not a cross-product anti-pattern library"
    has_real_case_db: "limited; sample agents/testcases, not an external 100-case market DB"
    is_opinionated: "high; insists on ideal state, tests, rubric, and iterative optimization"

  - repo: https://github.com/eclipse-lmos/lmos-router
    stars: 41
    positioning_claim: "Efficient agent routing with language and embedding models."
    actual_capability: "Kotlin routing library that resolves user messages to agent routing specs using LLM, vector, and hybrid classifiers; includes benchmark data."
    input_type: "agent routing specs plus context/user message"
    output_type: "selected agent/address"
    knowledge_source: "user-defined agent specs, train/test benchmark CSVs, LLM/vector classifiers"
    has_anti_patterns: false
    has_real_case_db: "routing benchmark data only, not product design cases"
    is_opinionated: "medium; strong on routing architecture and evaluation, neutral on product design"

  - repo: https://github.com/DemonDamon/AgenticX
    stars: 130
    positioning_claim: "Unified production-ready multi-agent framework with Meta-Agent orchestration."
    actual_capability: "Large Python SDK + CLI + Studio/Desktop platform with ReActAgent primitive, meta-agent dispatcher, teams, memory, tools, MCP, A2A, sandbox, skills, observability, evaluation, safety."
    input_type: "developer-defined agents/workflows/sessions/tasks"
    output_type: "runtime orchestration, agent teams, traces, skills, executable workflows"
    knowledge_source: "framework modules, skill ecosystem, runtime observations, evaluation sets"
    has_anti_patterns: "partial; security advisory, safety layer, dangerous-pattern scan gates"
    has_real_case_db: false
    is_opinionated: "high on runtime architecture; not a market-pattern advisor"
```

## Section 1: 5 种 Meta-Agent 流派分类

### 1. 递归/层级编排型

代表：ROMA、AgenticX。

核心形态是把 meta-agent 当成运行时结构：Planner/Atomizer/Executor/Aggregator/Verifier 或 CEO dispatcher/sub-agent/team manager。输入是任务，输出是分解执行后的结果。它们更像 agent runtime，而不是帮用户判断“该设计哪类 agent 产品”。

### 2. Agent/多 Agent 项目生成器型

代表：DannyMac180/meta-agent、multi-agent-generator、ruslanmv/agent-generator。

核心形态是从自然语言或 guided spec 生成代码、配置、项目 scaffold。知识来源主要是框架模板、tool catalog、JSON schema 和 supported framework list。它们回答“怎么生成一个可跑项目”，不太回答“这个产品形态是否会踩真实反模式”。

### 3. 蓝图/Skill/Action-Space 设计型

代表：The Architect、appautomaton/agent-designer、shreyas-lyzr/agent-designer、fltman/agent-builder。

核心形态是生成或组织 agent 使用的说明书、技能、工具 schema、蓝图和上下文结构。它们和你的项目最接近，因为都站在“设计 agent”这一层，但多数仍面向单个技术环境：Claude Code、skills、PDF-to-agent 或工具 action space。

### 4. 路由/调度型

代表：lmos-router，另有大量小型 agent-router 项目。

核心形态是把用户请求路由到已有 agent、模型或技能。输入是 agent specs 和消息，输出是 selected agent/address。它们很重视分类器、embedding、benchmark 和 gateway，但不负责生成反模式知识库或架构判断。

### 5. 自评估/自优化型

代表：slowman2084/meta-agent。

核心形态是让 AI 帮用户定义 ideal state、测试用例、rubric，然后迭代 prompt/agent。它的差异化不在架构分类，而在“让 agent 达标”。它和你的项目可以互补：你的项目判断该走什么设计模式，它可以把某个模式下的 agent 继续调优。

## Section 2: 我的项目定位

这里的“我的项目”指当前仓库：`agents_db_full_100.*`、`agents_constraints_*`、`patterns/P-01...P-13`、`tag_taxonomy_v1.yaml`、`anti_patterns.yaml` 和 `recommendation_rules.yaml` 组成的 meta-agent pattern/anti-pattern 知识库。

### 类似已有项目的维度

- 和 **The Architect** 类似：都输出设计/蓝图，而不是只给一句聊天回答。
- 和 **shreyas-lyzr/agent-designer** 类似：都关心 agent action space、tool design、progressive disclosure、失败模式。
- 和 **multi-agent-generator / agent-generator** 类似：都可以成为生成 agent/project 的前置决策层。
- 和 **lmos-router** 类似：都有 matching/routing 思路，可以把用户请求映射到某类 agent/pattern。
- 和 **slowman2084/meta-agent** 类似：都比普通 agent 更关注 evaluation、rubric、ideal state 和迭代闭环。

### 独特的维度

1. **真实案例数据库是核心资产。**  
   现有项目多基于框架模板、用户 spec、论文 benchmark 或自身技能文档。你的项目有 100 个 agent 产品/框架 case、约束抽取、聚类、pattern 和 anti-pattern，这更像“agent 产品架构经验库”。

2. **反模式库是显式一等对象。**  
   很多项目有 safety 或 best practices，但很少维护 `anti_patterns_INDEX.md` 这种跨产品失败模式库，并把它和 pattern 推荐相连。

3. **不是先生成代码，而是先判断该不该这么设计。**  
   生成器项目倾向于“你说需求，我给 scaffold”。你的项目更像 architecture advisor：先问这是 P-01、本地代码协作，还是 P-03 浏览器代理，还是 P-10 开放自治循环；并说明 when_NOT_to_recommend。

4. **强观点来自失败教训。**  
   现有很多工具是中立平台，强调“支持 CrewAI/LangGraph/ReAct/多模型”。你的项目可以明确说“这种形态会死在成本不可控、工具协议失败、权限边界、上下文污染或人工接管缺失上”。

5. **横跨产品形态，而不是锁在单一 runtime。**  
   ROMA/AgenticX 是 runtime，The Architect 是 Claude Code 蓝图，LMOS 是 router。你的项目的 pattern taxonomy 横跨代码协作、GUI 操作、客服、RAG、研究、BI、销售招聘、高风险专业、陪伴角色等产品场景。

### 是否构成真实差异化

结论：**构成真实差异化，但前提是定位成“agent 产品/架构设计顾问”，而不是泛泛的 meta-agent generator。**

如果对外说“meta-agent”，会和 ROMA、AgenticX、DannyMac180/meta-agent、multi-agent-generator 混在一起；这个词太宽。更清晰的定位是：

> A case-backed agent architecture advisor that maps user goals to proven agent product patterns, warns against anti-patterns, and can generate implementation scaffolds only after the design choice is justified.

也就是说，差异化不是“我也能生成 agent”，而是：

- 先做模式识别和反模式审计。
- 推荐时能回溯到真实 case 和 evidence。
- 产物可以是 design brief、pattern recommendation、risk checklist、再到代码模板。

这不是没人做过的“冷门细分”，而是现有生成器/编排器普遍缺少的上游决策层。真实价值在于减少错误架构选择，而不是替代 CrewAI/LangGraph/Claude Code 这类执行层。

### 当前短板

- 还没有产品化的问答/路由 runtime，现有更多是知识库 artifact。
- `recommendation_rules.yaml` 是 v1_draft，尚未用真实用户输入验证。
- 还缺 claim-to-case 的自动 backtrace。
- 还没有把 pattern 选择直接接到模板生成，例如 `react_loop.py.j2`、`agent_spec.yaml.j2`、`anti_pattern_checklist.md.j2`。

## Section 3: 可参考的子能力

可以借鉴的能力，不等于照搬项目定位：

- **Guided interview**：借鉴 The Architect、DannyMac180/meta-agent。你的 meta-agent 可以先问少量结构化问题，再映射 pattern。
- **Blueprint artifact**：借鉴 The Architect。输出不只是一段建议，而是包含目标、边界、工具、memory、权限、anti-pattern、评估计划的 Markdown blueprint。
- **Project scaffold**：借鉴 multi-agent-generator、ruslanmv/agent-generator。等 pattern 选定后，再生成对应模板，而不是一上来就 scaffold。
- **Tool/action-space audit**：借鉴 shreyas-lyzr/agent-designer。可以把你的 anti-pattern 库扩展为 tool schema audit checklist。
- **Progressive disclosure skills**：借鉴 appautomaton/agent-designer。把 pattern、anti-pattern、case evidence 做成分层加载，而不是一次塞入 prompt。
- **PDF/document-to-agent workflow**：借鉴 fltman/agent-builder。你的案例库未来可支持“从用户内部 SOP/故障复盘生成局部 pattern/anti-pattern”。
- **Rubric/testcase loop**：借鉴 slowman2084/meta-agent。每个 pattern 推荐可以生成 eval cases 和 rubric，验证 agent 是否真的符合该形态。
- **Routing specs + benchmark**：借鉴 lmos-router。把 `recommendation_rules.yaml` 做成可测的 routing benchmark：输入用户需求，输出 pattern_id，记录 top-k accuracy。
- **Runtime safety/eval hooks**：借鉴 AgenticX。你的模板层可以带 safety gate、observability、trace-to-evalset，而不是只生成裸 loop。
- **Sandbox verification**：借鉴 ruslanmv/agent-generator 的 verification 思路。每个模板生成后自动跑结构检查、schema 检查和 anti-pattern checklist。

## Recommended Positioning Statement

```text
This project is not another agent framework or agent generator.
It is a case-backed meta-agent design advisor: it classifies a user's agent idea
into proven product patterns, explains the operational constraints, flags known
anti-patterns, and only then generates pattern-specific scaffolds or checklists.
```

## Sources

- https://github.com/sentient-agi/ROMA
- https://github.com/DannyMac180/meta-agent
- https://github.com/aakriti1318/multi-agent-generator
- https://github.com/ruslanmv/agent-generator
- https://github.com/Hainrixz/the-architect
- https://github.com/appautomaton/agent-designer
- https://github.com/shreyas-lyzr/agent-designer
- https://github.com/fltman/agent-builder
- https://github.com/slowman2084/meta-agent
- https://github.com/eclipse-lmos/lmos-router
- https://github.com/DemonDamon/AgenticX

