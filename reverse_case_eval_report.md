# Reverse Case Eval Report

Cases evaluated: 100
Top-1 architecture match: 95/100 = 95.0%
Top-2 architecture match: 98/100 = 98.0%

## Evaluation Limitations

- Framework cases are marked as `multi_valid` when the product is an SDK or runtime that can support several architecture patterns.
- For those cases, `valid_base_patterns` is the ground-truth candidate set, and Top-1 is counted correct if the advisor's first base is in that set.

## By Business Pattern

| Pattern | n | Top-1 | Top-2 |
|---|---:|---:|---:|
| P-01 | 6 | 83.3% | 100.0% |
| P-02 | 7 | 100.0% | 100.0% |
| P-03 | 10 | 100.0% | 100.0% |
| P-04 | 8 | 100.0% | 100.0% |
| P-05 | 8 | 100.0% | 100.0% |
| P-06 | 6 | 66.7% | 83.3% |
| P-07 | 6 | 100.0% | 100.0% |
| P-08 | 7 | 100.0% | 100.0% |
| P-09 | 12 | 100.0% | 100.0% |
| P-10 | 5 | 80.0% | 80.0% |
| P-11 | 8 | 100.0% | 100.0% |
| P-12 | 7 | 100.0% | 100.0% |
| P-13 | 10 | 90.0% | 100.0% |

## By Expected Architecture

| Expected architecture | n | Top-1 | Top-2 | Most common top-1 predictions |
|---|---:|---:|---:|---|
| autonomous_loop | 5 | 80.0% | 80.0% | autonomous_loop (4), observe_act_loop (1) |
| multi_agent_graph_runtime + observe_act_loop | 6 | 100.0% | 100.0% | multi_agent_graph_runtime (5), observe_act_loop (1) |
| multi_agent_graph_runtime + observe_act_loop + autonomous_loop | 1 | 100.0% | 100.0% | observe_act_loop (1) |
| multi_agent_graph_runtime + observe_act_loop + rag_tool_workflow_platform | 3 | 100.0% | 100.0% | multi_agent_graph_runtime (1), rag_tool_workflow_platform (1), observe_act_loop (1) |
| multi_agent_graph_runtime + observe_act_loop + structured_data_pipeline | 2 | 100.0% | 100.0% | observe_act_loop (1), multi_agent_graph_runtime (1) |
| observe_act_loop | 37 | 94.6% | 100.0% | observe_act_loop (35), structured_data_pipeline (1), plan_retrieve_synthesize (1) |
| observe_act_loop + multi_agent_graph_runtime | 7 | 100.0% | 100.0% | observe_act_loop (5), multi_agent_graph_runtime (2) |
| observe_act_loop + structured_data_pipeline | 9 | 100.0% | 100.0% | observe_act_loop (8), structured_data_pipeline (1) |
| observe_act_loop + structured_data_pipeline + plan_retrieve_synthesize | 6 | 100.0% | 100.0% | observe_act_loop (4), structured_data_pipeline (2) |
| observe_act_loop + structured_data_pipeline + rag_tool_workflow_platform | 1 | 100.0% | 100.0% | observe_act_loop (1) |
| plan_retrieve_synthesize | 8 | 100.0% | 100.0% | plan_retrieve_synthesize (8) |
| plan_retrieve_synthesize + structured_data_pipeline + observe_act_loop | 8 | 100.0% | 100.0% | plan_retrieve_synthesize (3), observe_act_loop (3), structured_data_pipeline (2) |
| rag_tool_workflow_platform | 6 | 66.7% | 83.3% | rag_tool_workflow_platform (4), observe_act_loop (1), structured_data_pipeline (1) |
| structured_data_pipeline | 1 | 100.0% | 100.0% | structured_data_pipeline (1) |

## Top-1 Misses

- 007 Manus: expected ['autonomous_loop'], got ['observe_act_loop']
- 040 Notion AI: expected ['rag_tool_workflow_platform'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 041 Limitless: expected ['observe_act_loop'], got ['structured_data_pipeline', 'observe_act_loop']
- 044 Phind: expected ['observe_act_loop'], got ['plan_retrieve_synthesize', 'observe_act_loop']
- 087 Haystack: expected ['rag_tool_workflow_platform'], got ['structured_data_pipeline', 'rag_tool_workflow_platform']
