# Reverse Case Eval Report After Guarded Fix

Cases evaluated: 100

## Headline Metrics

| Metric | Before guarded fix | After guarded fix | Delta |
|---|---:|---:|---:|
| Overall Top-1 | 57/100 = 57.0% | 84/100 = 84.0% | +27.0 pp |
| Overall Top-2 | 76/100 = 76.0% | 91/100 = 91.0% | +15.0 pp |
| Former guarded subset Top-1 | 1/29 = 3.4% | 29/29 = 100.0% | +96.6 pp |
| Structured data pipeline subset Top-1 | 2/7 = 28.6% | 1/7 = 14.3% | -14.3 pp |

## Interpretation

- The guarded taxonomy fix worked. The former guarded subset now maps cleanly to concrete base patterns plus the `guarded` modifier.
- The new overall score clears the expected 70% Top-1 threshold, and Top-2 improved rather than regressed.
- The remaining main failure is not guarded. It is `structured_data_pipeline`, especially interactive data-analysis and text-to-SQL cases being absorbed by `observe_act_loop`.
- `observe_act_loop` is still broad: it is top-1 in 62/100 cases. Most are correct, but 12 of those are Top-1 misses, concentrated in P-08 and P-09.

## By Business Pattern

| Pattern | n | Top-1 | Top-2 | Most common top-1 predictions |
|---|---:|---:|---:|---|
| P-01 | 6 | 83.3% | 100.0% | observe_act_loop (5), plan_retrieve_synthesize (1) |
| P-02 | 7 | 100.0% | 100.0% | observe_act_loop (5), multi_agent_graph_runtime (2) |
| P-03 | 10 | 100.0% | 100.0% | observe_act_loop (10) |
| P-04 | 8 | 100.0% | 100.0% | observe_act_loop (8) |
| P-05 | 8 | 100.0% | 100.0% | plan_retrieve_synthesize (8) |
| P-06 | 6 | 66.7% | 83.3% | rag_tool_workflow_platform (4), observe_act_loop (1), structured_data_pipeline (1) |
| P-07 | 6 | 100.0% | 100.0% | observe_act_loop (4), structured_data_pipeline (2) |
| P-08 | 7 | 14.3% | 42.9% | observe_act_loop (6), structured_data_pipeline (1) |
| P-09 | 12 | 58.3% | 75.0% | multi_agent_graph_runtime (7), observe_act_loop (4), rag_tool_workflow_platform (1) |
| P-10 | 5 | 80.0% | 80.0% | autonomous_loop (4), observe_act_loop (1) |
| P-11 | 8 | 100.0% | 100.0% | plan_retrieve_synthesize (3), observe_act_loop (3), structured_data_pipeline (2) |
| P-12 | 7 | 100.0% | 100.0% | observe_act_loop (6), structured_data_pipeline (1) |
| P-13 | 10 | 90.0% | 100.0% | observe_act_loop (9), structured_data_pipeline (1) |

## Key Subsets

- Former guarded subset (P-04/P-07/P-11/P-12): Top-1 29/29 = 100.0%, Top-2 29/29 = 100.0%
- Structured data pipeline subset (P-08): Top-1 1/7 = 14.3%, Top-2 3/7 = 42.9%
- Multi-agent graph runtime subset (P-09): Top-1 7/12 = 58.3%, Top-2 9/12 = 75.0%
- Observe-act top-1 predictions: Top-1 50/62 = 80.6%, Top-2 53/62 = 85.5%

Observe-act top-1 prediction count: 62/100 = 62.0%.
Wrong observe-act top-1 predictions by business pattern: P-08=6, P-09=4, P-10=1, P-06=1

## By Expected Architecture

| Expected architecture | n | Top-1 | Top-2 | Most common top-1 predictions |
|---|---:|---:|---:|---|
| autonomous_loop | 5 | 80.0% | 80.0% | autonomous_loop (4), observe_act_loop (1) |
| multi_agent_graph_runtime | 12 | 58.3% | 75.0% | multi_agent_graph_runtime (7), observe_act_loop (4), rag_tool_workflow_platform (1) |
| observe_act_loop | 34 | 94.1% | 100.0% | observe_act_loop (32), structured_data_pipeline (1), plan_retrieve_synthesize (1) |
| observe_act_loop + multi_agent_graph_runtime | 7 | 100.0% | 100.0% | observe_act_loop (5), multi_agent_graph_runtime (2) |
| observe_act_loop + structured_data_pipeline | 7 | 100.0% | 100.0% | observe_act_loop (6), structured_data_pipeline (1) |
| observe_act_loop + structured_data_pipeline + plan_retrieve_synthesize | 6 | 100.0% | 100.0% | observe_act_loop (4), structured_data_pipeline (2) |
| plan_retrieve_synthesize | 8 | 100.0% | 100.0% | plan_retrieve_synthesize (8) |
| plan_retrieve_synthesize + structured_data_pipeline + observe_act_loop | 8 | 100.0% | 100.0% | plan_retrieve_synthesize (3), observe_act_loop (3), structured_data_pipeline (2) |
| rag_tool_workflow_platform | 6 | 66.7% | 83.3% | rag_tool_workflow_platform (4), observe_act_loop (1), structured_data_pipeline (1) |
| structured_data_pipeline | 7 | 14.3% | 42.9% | observe_act_loop (6), structured_data_pipeline (1) |

## Top-1 Misses

- 007 Manus (P-10): expected ['autonomous_loop'], got ['observe_act_loop']
- 015 PandasAI (P-08): expected ['structured_data_pipeline'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 040 Notion AI (P-06): expected ['rag_tool_workflow_platform'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 041 Limitless (P-13): expected ['observe_act_loop'], got ['structured_data_pipeline', 'observe_act_loop']
- 044 Phind (P-01): expected ['observe_act_loop'], got ['plan_retrieve_synthesize', 'observe_act_loop']
- 048 Julius (P-08): expected ['structured_data_pipeline'], got ['observe_act_loop', 'structured_data_pipeline']
- 057 Hex Magic AI (P-08): expected ['structured_data_pipeline'], got ['observe_act_loop']
- 059 Defog.ai (P-08): expected ['structured_data_pipeline'], got ['observe_act_loop', 'structured_data_pipeline']
- 060 Outerbase EZQL (P-08): expected ['structured_data_pipeline'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 063 CAMEL-AI (P-09): expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'multi_agent_graph_runtime']
- 087 Haystack (P-06): expected ['rag_tool_workflow_platform'], got ['structured_data_pipeline', 'rag_tool_workflow_platform']
- 089 PydanticAI (P-09): expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'structured_data_pipeline']
- 090 Mastra (P-09): expected ['multi_agent_graph_runtime'], got ['rag_tool_workflow_platform', 'multi_agent_graph_runtime']
- 091 Qwen-Agent (P-09): expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'rag_tool_workflow_platform']
- 092 XAgent (P-09): expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'autonomous_loop']
- 094 DB-GPT (P-08): expected ['structured_data_pipeline'], got ['observe_act_loop', 'plan_retrieve_synthesize']

## Next Diagnostic Targets

- P-08: split interactive data-analysis loop from true batch structured-data pipeline, or add a module that distinguishes conversation-driven data exploration from record-level batch validation.
- P-09: strengthen framework/runtime signals so developer SDKs with agents/tools/state graphs do not collapse into generic observe-act loops.
- P-06: distinguish workspace-embedded knowledge assistants from RAG workflow platforms.
