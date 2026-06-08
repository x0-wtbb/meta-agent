# React Loop 设计

## 1. 定位

这个项目是一个面向 agent 产品/框架的 meta-agent 知识库。这里的
`react_loop` 不应该只等同于 P-10「早期自治循环与通用任务沙箱」；它更适合作为项目运行时的通用控制流原语：观察项目证据、推理约束、执行一个有边界的动作、检查结果、再调整下一步。

在本仓库中，`react_loop` 要服务三类任务：

1. 基于 `patterns/recommendation_rules.yaml` 推荐合适的 pattern。
2. 基于案例库和约束库生成或修订 pattern/design artifact。
3. 用 `anti_patterns.yaml`、`anti_patterns_INDEX.md` 和 taxonomy 审计生成结果。

目标不是做一个无限自主的 AutoGPT 式循环，而是一个有状态、有证据、有上限、可审计的 ReAct loop。

## 2. 设计原则

- **证据优先**：重要判断必须能追到 `patterns/*.yaml`、`agents_db_full_100.yaml`、`agents_constraints_*` 或 `anti_patterns*`。
- **显式状态**：循环依赖结构化 task state，不把关键状态藏在对话记忆里。
- **小步动作**：每一步只做读取、打分、写入、验证或提问中的一种；高风险动作拆成 preview 和确认。
- **有界自治**：每次运行都要有 iteration、tool call、时间、成本和无进展上限。
- **反模式内置**：安全、上下文、可观测性、人工接管和验证不是最后补丁，而是循环 gate。
- **人工接管正常化**：目标模糊、证据不足、高风险写操作时，应暂停并问一个短问题或交给用户审查。

## 3. 总体循环

```mermaid
flowchart TD
  A["用户请求"] --> B["Intake: 目标与范围"]
  B --> C["Observe: 读取仓库证据"]
  C --> D["Extract: 抽取信号与约束"]
  D --> E["Score: 给候选 pattern 打分"]
  E --> F["Decide: 选择下一步动作"]
  F --> G{"动作类型"}
  G --> H["Ask: 澄清问题"]
  G --> I["Read: 继续取证"]
  G --> J["Write: 生成或修改 artifact"]
  G --> K["Answer: 输出结果"]
  I --> C
  H --> A
  J --> L["Verify: 结构/证据/反模式检查"]
  L --> M{"通过 gate?"}
  M -->|否| D
  M -->|是| K
```

单次 iteration 的顺序：

1. **Observe**：读取当前决策所需的最小证据。
2. **Think**：更新状态，打分候选方案，识别风险，选择一个动作。
3. **Act**：执行一个有边界的动作。
4. **Verify**：检查产物是否通过 schema、证据、反模式和范围 gate。
5. **Terminate or continue**：满足验收条件则结束；否则在上限内继续。

## 4. 状态契约

循环状态应可序列化，便于后续实现 trace、resume 和审计。

```yaml
run_state:
  run_id: string
  user_request:
    raw: string
    normalized_goal: string
    requested_output: answer | design_doc | yaml_patch | audit | code
    ambiguity_level: low | medium | high
  scope:
    allowed_files: [string]
    write_allowed: boolean
    external_research_allowed: boolean
    max_iterations: integer
    max_tool_calls: integer
    max_minutes: integer
    no_progress_limit: integer
  evidence:
    loaded_files:
      - path: string
        purpose: string
        relevant_sections: [string]
    citations:
      - claim_id: string
        source_file: string
        source_key: string
        evidence_cases: [string]
  signals:
    user_signals: [string]
    task_signals: [string]
    control_flow_signals: [react_loop | workflow | hybrid | multi_agent | plan_then_execute]
    risk_signals: [string]
  candidates:
    - pattern_id: string
      score: number
      matched_signals: [string]
      negative_signals: [string]
      confidence: low | medium | high
  plan:
    acceptance_criteria: [string]
    next_action: string
    open_questions: [string]
  trace:
    - step_id: integer
      observation: string
      reasoning_summary: string
      action:
        type: read | score | ask | write | validate | answer
        target: string
      result: string
      gate_status: pass | fail | skipped
  final:
    status: completed | blocked | needs_user_input | limit_reached
    output_files: [string]
    residual_risks: [string]
```

## 5. 核心节点

### 5.1 Intake Node

输入：用户原始请求。

职责：

- 将用户目标归一成一句话。
- 判断输出类型：回答、设计文档、YAML patch、审计报告或代码实现。
- 识别显式限制：例如「不要改文件」「只解释」「完整设计」「使用现有 pattern」。
- 初始化范围与循环上限。

默认上限：

```yaml
max_iterations: 8
max_tool_calls: 30
max_minutes: 20
no_progress_limit: 2
```

### 5.2 Evidence Loader

项目内优先证据源：

- `patterns/INDEX.md`：pattern 清单。
- `patterns/*.yaml`：每个 pattern 的约束、案例、推荐信号和反模式。
- `patterns/recommendation_rules.yaml`：聚合后的匹配规则。
- `tag_taxonomy_v1.yaml`：归一化 tag 与 tag 描述。
- `tag_mapping.yaml`：原始 tag 到归一 tag 的映射。
- `anti_patterns.yaml`、`anti_patterns_INDEX.md`：失败模式与 gate。
- `agents_db_full_100.yaml`：case 级证据。
- `agents_constraints_full_100_v2.yaml`：constraint 级证据。

读取顺序：

1. 先读 index 和 recommendation rules。
2. 再读与请求或候选 control flow 匹配的 pattern 文件。
3. 需要验证设计时，再读 taxonomy 和 anti-pattern。
4. 只有当关键判断需要 case backtrace 时，才读完整 case 数据库片段。

### 5.3 Signal Extractor

Signal extractor 将用户请求转成结构化匹配信号。

信号类别：

- 用户语言：如「自动循环」「工具调用」「浏览器操作」「改代码」「知识库」「多 agent」「人工审核」。
- 任务对象：repo、browser、ticket、customer message、database、document、spreadsheet、character、game state。
- 输出类型：patch、PR、引用报告、workflow、structured output、action log、design doc。
- 控制流需求：one-shot answer、workflow、react_loop、plan_then_execute、multi_agent、hybrid。
- 风险标志：外部副作用、shell/code execution、隐私数据、高风险专业判断、长流程自治、成本暴露。

选择 `react_loop` 的条件：

- agent 必须调用工具、观察结果并调整下一步。
- 每次动作后环境状态会变化。
- 失败恢复依赖新观察，而不是只依赖预先计划。
- 最终产物需要包含 action trace、验证结果或修订后的 artifact。

### 5.4 Pattern Scorer

打分应足够确定，便于调试和回放。

```yaml
score_rules:
  explicit_pattern_or_tag_match: 4
  direct_user_signal_match: 3
  direct_task_signal_match: 3
  control_flow_match: 2
  tool_or_memory_match: 2
  risk_or_anti_pattern_match: 1
  when_not_to_recommend_match: -5
  missing_required_context: -2
  high_risk_without_handoff: -4
```

Tie-breaker：

1. 当用户请求命中客服、销售、BI、法律、医疗、代码等垂直场景时，优先具体垂直 pattern，而不是 P-10。
2. 用户要 SDK、framework、runtime、graph、tool protocol 或可复用编排层时，优先 P-09。
3. 任务主要是操作已有浏览器/GUI 时，优先 P-03。
4. 只有在开放目标、通用任务沙箱、没有稳定垂直 workflow 时，才优先 P-10。
5. 如果两个 pattern 对应同一产品的不同层，可以输出 hybrid stack。

### 5.5 Planner

Planner 不默认生成庞大计划，而是选择下一个可验证动作。

允许动作：

- `read_more`：读取特定文件或片段。
- `ask_user`：当歧义阻塞安全推进时，问一个简短问题。
- `draft_artifact`：生成新设计文档或 YAML artifact。
- `patch_artifact`：修改已有 artifact。
- `validate`：执行 schema、一致性或 anti-pattern 检查。
- `answer`：输出最终结果。

规划规则：

```text
如果下一步动作无法验证，就把它拆小。
```

### 5.6 Action Executor

每类动作都要有前置条件和输出。

```yaml
action_contract:
  read_more:
    preconditions: ["target file exists", "purpose is known"]
    output: ["evidence.loaded_files update"]
  ask_user:
    preconditions: ["ambiguity blocks safe progress"]
    output: ["one to three concrete questions"]
  draft_artifact:
    preconditions: ["acceptance criteria exist", "source evidence loaded"]
    output: ["new file path", "summary of created sections"]
  patch_artifact:
    preconditions: ["target file read", "scope is narrow"]
    output: ["diff", "updated file path"]
  validate:
    preconditions: ["artifact exists"]
    output: ["gate report"]
  answer:
    preconditions: ["acceptance criteria met or blocker known"]
    output: ["final response"]
```

### 5.7 Verifier

通用 gate：

- **Schema gate**：YAML 能解析；Markdown 标题、代码块和链接结构合理。
- **Project fit gate**：设计引用真实存在的 repo 文件和 pattern 名称。
- **Evidence gate**：关键判断能追到 source file、source key 或 evidence case。
- **Anti-pattern gate**：至少检查 AP-01、AP-02、AP-03、AP-07、AP-09、AP-10、AP-14、AP-19、AP-21、AP-23、AP-25。
- **Scope gate**：改动限于用户请求和当前 artifact 边界。
- **Termination gate**：最终输出说明完成文件、验证动作和残余风险。

如果生成 pattern YAML，额外检查：

- `pattern_id`、`name`、`defining_constraints`、`typical_design_choices`、`canonical_examples`、`anti_patterns`、`when_to_recommend`、`when_NOT_to_recommend` 是否存在。
- `evidence_cases` 是否是有效 case ID。
- `when_NOT_to_recommend` 是否指向已存在 pattern。

## 6. 安全与权限模型

这个项目研究的 agent 经常接触工具、文件、浏览器、shell 和外部系统，所以 loop 必须区分动作类型。

```yaml
action_classes:
  read_only:
    examples: ["search files", "read YAML", "summarize evidence"]
    confirmation: never
  reversible_write:
    examples: ["edit Markdown", "edit YAML", "generate derived report"]
    confirmation: normally not required, but diff must be inspectable
  local_execution:
    examples: ["run parser", "run tests", "run formatting"]
    confirmation: not required if command is project-local and non-destructive
  external_side_effect:
    examples: ["publish", "send message", "open PR", "update external system"]
    confirmation: required unless user explicitly requested it
  irreversible_or_sensitive:
    examples: ["delete data", "change credentials", "run untrusted code"]
    confirmation: required; prefer refusal or sandboxing
```

原则：不能把高风险动作藏在「自治」里。风险不明时，先给 preview，再交给用户确认。

## 7. 失败处理

```yaml
failure_policy:
  no_relevant_pattern:
    response: "fallback to taxonomy tags, then explain missing pattern gap"
  conflicting_patterns:
    response: "return top two candidates with decision boundary"
  insufficient_evidence:
    response: "load case database or ask user for missing domain context"
  invalid_yaml:
    response: "repair syntax before continuing design work"
  repeated_no_progress:
    response: "stop after no_progress_limit and summarize blocker"
  high_risk_action:
    response: "switch to preview/handoff mode"
  tool_failure:
    response: "record failed tool, retry once if idempotent, then choose fallback"
```

无进展判断：

- 候选 pattern 分数连续两轮不变，且没有新证据进入。
- 同一个验证错误在一次修复后仍重复出现。
- 因用户目标不足，loop 无法在候选方案间做安全选择。

## 8. 输出模式

### 8.1 Recommendation Mode

适用于用户问「该选哪个 pattern/架构」。

输出：

- 推荐 pattern 或 hybrid stack。
- 置信度。
- 命中的 user/task signals。
- 为什么拒绝接近候选。
- 需要防的 anti-pattern。

### 8.2 Design Mode

适用于用户要求「完整设计」。

输出：

- 目标与边界。
- 循环图。
- 状态契约。
- 节点和 action contract。
- 工具、memory、context 策略。
- 安全与 human-in-the-loop 策略。
- evaluation plan。
- implementation roadmap。

### 8.3 Artifact Edit Mode

适用于用户要求更新仓库 artifact。

输出：

- 新增或修改的文件。
- 已执行的验证。
- 残余风险。

### 8.4 Audit Mode

适用于审计已有设计。

输出：

- 按严重程度排序的 findings。
- 文件和章节引用。
- 缺失 gate、证据或 anti-pattern coverage。

## 9. 与现有 pattern 的边界

`react_loop` 是控制流，不是单独产品类别。它与现有 pattern 的关系如下：

- **P-01 本地代码协作**：可使用 ReAct loop 做读文件、改代码、跑测试、看 diff 的短循环。
- **P-03 浏览器/GUI 操作代理**：典型 ReAct loop，观察页面状态、执行 UI action、再观察。
- **P-08 数据分析工作台**：生成 SQL/Python、执行、看错误或结果、修正。
- **P-09 多 agent 与工具编排框架**：如果用户在设计 runtime/SDK，`react_loop` 是其中一个可实现的 control-flow primitive。
- **P-10 早期自治循环**：是开放目标产品模式，不应作为所有 ReAct loop 的默认归宿。
- **P-13 消费陪伴/角色**：对话和角色状态可形成轻量 ReAct loop，但通常不以工具完成任务为核心。

推荐逻辑：先判断用户场景，再判断控制流；不要只因为出现「循环」「自动」就直接落到 P-10。

## 10. 实现路线

### V0：文档化手动循环

- 以本文档作为当前设计源。
- 在生成或修改 repo artifact 时人工执行这个 loop。
- 用本地命令验证 Markdown/YAML 的结构和引用文件是否存在。

### V1：脚本化 matcher

如果后续开始加代码，建议目录：

```text
src/react_loop/
  state.ts
  evidence_loader.ts
  signal_extractor.ts
  pattern_scorer.ts
  planner.ts
  verifier.ts
  trace_store.ts
tests/react_loop/
  fixtures/
  pattern_scorer.test.ts
  verifier.test.ts
```

核心 API：

```ts
type ReactLoopResult = {
  status: "completed" | "needs_user_input" | "blocked" | "limit_reached";
  answer: string;
  outputFiles: string[];
  trace: LoopTraceStep[];
  residualRisks: string[];
};

async function runReactLoop(
  request: string,
  options: LoopOptions,
): Promise<ReactLoopResult>;
```

### V2：证据回溯

- 为生成设计中的每个关键 claim 记录 source mapping。
- 校验 `evidence_cases` 是否存在于 `agents_db_full_100.yaml`。
- 生成一份「本次运行咨询了哪些 pattern/anti-pattern」报告。

### V3：评估集

测试 prompt：

- 「我要做一个本地代码协作 agent」应优先 P-01。
- 「我要让 agent 点网页、填表、下载文件」应优先 P-03。
- 「我要搭一个 agent SDK/多 agent 编排框架」应优先 P-09。
- 「我要 AutoGPT 那种给目标自己跑」应优先 P-10。
- 「我要给客服工单自动回复并能转人工」应优先 P-04。

指标：

- Top-1 pattern accuracy。
- `when_NOT_to_recommend` 命中时的 redirect 正确率。
- Evidence coverage ratio。
- Anti-pattern gate coverage。
- 不必要澄清问题数量。
- 每次完成任务的 loop iteration 数。

## 11. 验收标准

一个完整的项目级 `react_loop` 应满足：

- 区分跨 pattern 的 ReAct 控制流与 P-10 这一产品模式。
- 能基于现有仓库文件完成推荐、设计、编辑和审计。
- 有显式状态、打分规则、动作契约、验证 gate 和停止条件。
- 在最终输出前暴露安全、上下文、成本、长流程和可观测性风险。
- 不进行无上限的自主执行。
- 后续可以平滑实现为代码，而不需要推翻当前数据模型。

