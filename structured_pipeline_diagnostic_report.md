# Structured Data Pipeline Diagnostic

## Goal

Diagnose why `structured_data_pipeline` evaluation accuracy is low, without assuming the advisor is wrong.

Input sources:

- `reverse_case_eval_results.jsonl` from the post-guarded-fix run
- `architecture_patterns.yaml`
- `patterns/P-08_data_analysis_sql.yaml`
- 100 reverse-eval case cards

## Summary

Cases matching the diagnostic filter:

- `ground_truth_base = structured_data_pipeline`
- `advisor_top1_base = observe_act_loop`

Total inspected: 6.

Human judgment:

- `advisor_correct`: 3
- `both_valid`: 3
- `ground_truth_correct`: 0
- `ambiguous`: 0

Main finding: the low score is mostly a ground-truth modeling issue, not a simple advisor failure. P-08 is a business pattern for data analysis / text-to-SQL / BI workbenches, but those products do not all share the `structured_data_pipeline` architecture.

The current `structured_data_pipeline` pattern is defined as:

- fixed stages
- batch records or files
- field-level status
- schema validation
- batch retry

Most failed P-08 cases instead look like:

- natural-language question
- schema/notebook/dataframe observation
- SQL/Python generation
- tool execution
- observe result or error
- revise, clarify, or continue

That control flow is closer to `observe_act_loop`, even though the domain is structured data.

## Case-Level Diagnosis

| case_id | user_need_summary | ground_truth_base | advisor_top1_base | human_judgment | reason | recommended_fix |
|---|---|---|---|---|---|---|
| 015 | PandasAI: ask questions over CSV/dataframes/databases and generate pandas/SQL, charts, code, and files | structured_data_pipeline | observe_act_loop | advisor_correct | The user path is conversational data analysis. The agent generates code or SQL, executes tools, observes results/errors, and may adjust the next step. This is not independent batch-record processing. | update_ground_truth |
| 048 | Julius: upload data, ask natural-language analysis questions, generate charts/models/explanations | structured_data_pipeline | observe_act_loop | both_valid | A one-shot upload-and-report flow can be modeled as a pipeline, but the product experience is chat-driven and iterative. `observe_act_loop` is a valid top-level control flow; `structured_data_pipeline` can be a subflow. | allow_multi_label |
| 057 | Hex Magic AI: generate SQL/Python and visualizations inside a notebook | structured_data_pipeline | observe_act_loop | advisor_correct | Notebook state changes after each generated cell, execution result, error, or user edit. The agent must re-observe code, outputs, and schema before deciding the next action. | update_ground_truth |
| 059 | Defog.ai: enterprise text-to-SQL over database schema, metadata, and semantic layer | structured_data_pipeline | observe_act_loop | both_valid | Production text-to-SQL can be a fixed chain: schema context -> SQL generation -> execution -> explanation. But chat/API usage plus SQL repair and clarification loops make `observe_act_loop` equally plausible. | allow_multi_label |
| 060 | Outerbase EZQL: generate and run SQL inside a database UI | structured_data_pipeline | observe_act_loop | advisor_correct | This is UI-embedded query construction. The agent observes schema/query results, acts by generating or running SQL, then observes errors/results and revises. The database domain does not make it a batch pipeline. | update_ground_truth |
| 094 | DB-GPT: build text-to-SQL, data apps, and AWEL agent workflows over enterprise databases | structured_data_pipeline | observe_act_loop | both_valid | This case is platform-shaped and mixed: text-to-SQL can be pipeline-like, data-app workflows can be graph/platform-like, and conversational database QA can be observe-act. A single base label is too coarse. | allow_multi_label |

## Diagnosis

### What Is Not The Problem

This is not primarily caused by the advisor ignoring structured data.

In most failed cases, the advisor explicitly noticed structured IO, database schema, SQL, tables, charts, and code. It still chose `observe_act_loop` because the described control flow depends on execution feedback, notebook/database state, user follow-up, or SQL repair.

That reasoning matches the task's judging rule:

- If the system generates SQL, executes tools, observes results, and decides whether to ask, fix, or re-query, it is closer to `observe_act_loop`.

### What Is The Problem

The evaluation maps all P-08 cases to one architecture:

```yaml
P-08 -> structured_data_pipeline
```

That mapping conflates a business/domain pattern with a control-flow pattern.

P-08 should probably split into architecture variants:

- `observe_act_loop`: conversational data analysis, notebook agents, database UI assistants, SQL repair loops
- `structured_data_pipeline`: batch file/dataframe processing, scheduled BI reports, deterministic extraction/validation/export flows
- `rag_tool_workflow_platform` or `multi_agent_graph_runtime`: data app platforms or workflow builders, depending on whether platform composition or graph runtime is central

## Recommended Next Fix

Primary recommendation: `allow_multi_label`.

Update the reverse-eval ground truth for P-08 from:

```python
"P-08": ["structured_data_pipeline"]
```

to a case-aware or variant-aware mapping, for example:

```python
"015": ["observe_act_loop"]
"048": ["observe_act_loop", "structured_data_pipeline"]
"057": ["observe_act_loop"]
"058": ["structured_data_pipeline"]
"059": ["observe_act_loop", "structured_data_pipeline"]
"060": ["observe_act_loop"]
"094": ["observe_act_loop", "structured_data_pipeline", "rag_tool_workflow_platform"]
```

Secondary recommendation: refine the architecture vocabulary.

Do not broaden `structured_data_pipeline` until it means every structured-data task. That would recreate the guarded problem. Instead, add or model a more specific decision point:

- module: `data_interaction_mode`
- candidate choices:
  - `batch_record_pipeline`: fixed batch processing, independent records, structured export
  - `interactive_query_loop`: NL question -> generate query/code -> execute -> observe -> revise
  - `notebook_state_loop`: observe notebook/cell/output state -> edit/run/explain -> observe again
  - `semantic_layer_query_service`: API-style text-to-SQL chain with schema/metric governance

This lets the advisor keep `observe_act_loop` as the base where the control flow is genuinely feedback-driven, while still preserving data-specific engineering practices.

## Conclusion

For the inspected failures, the advisor is mostly right to prefer `observe_act_loop`.

The low `structured_data_pipeline` score is mainly caused by overly broad ground truth: P-08 is a business pattern, not a single architecture pattern. The next evaluation fix should be case-aware or multi-label, then the remaining true pipeline cases can be used to decide whether the `structured_data_pipeline` description itself needs refinement.
