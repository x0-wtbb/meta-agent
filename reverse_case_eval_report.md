# Reverse Case Eval Report

Cases evaluated: 100
Top-1 architecture match: 57/100 = 57.0%
Top-2 architecture match: 76/100 = 76.0%

## By Business Pattern

| Pattern | n | Top-1 | Top-2 |
|---|---:|---:|---:|
| P-01 | 6 | 83.3% | 100.0% |
| P-02 | 7 | 100.0% | 100.0% |
| P-03 | 10 | 100.0% | 100.0% |
| P-04 | 8 | 0.0% | 62.5% |
| P-05 | 8 | 87.5% | 100.0% |
| P-06 | 6 | 66.7% | 83.3% |
| P-07 | 6 | 0.0% | 16.7% |
| P-08 | 7 | 28.6% | 42.9% |
| P-09 | 12 | 66.7% | 75.0% |
| P-10 | 5 | 80.0% | 100.0% |
| P-11 | 8 | 12.5% | 37.5% |
| P-12 | 7 | 0.0% | 57.1% |
| P-13 | 10 | 90.0% | 100.0% |

## By Expected Architecture

| Expected architecture | n | Top-1 | Top-2 | Most common top-1 predictions |
|---|---:|---:|---:|---|
| autonomous_loop | 5 | 80.0% | 100.0% | autonomous_loop (4), observe_act_loop (1) |
| guarded_business_workflow | 29 | 3.4% | 44.8% | observe_act_loop (22), structured_data_pipeline (3), plan_retrieve_synthesize (3), guarded_business_workflow (1) |
| multi_agent_graph_runtime | 12 | 66.7% | 75.0% | multi_agent_graph_runtime (8), observe_act_loop (4) |
| observe_act_loop | 26 | 92.3% | 100.0% | observe_act_loop (24), structured_data_pipeline (1), plan_retrieve_synthesize (1) |
| observe_act_loop + multi_agent_graph_runtime | 7 | 100.0% | 100.0% | observe_act_loop (5), multi_agent_graph_runtime (2) |
| plan_retrieve_synthesize | 8 | 87.5% | 100.0% | plan_retrieve_synthesize (7), observe_act_loop (1) |
| rag_tool_workflow_platform | 6 | 66.7% | 83.3% | rag_tool_workflow_platform (4), observe_act_loop (1), structured_data_pipeline (1) |
| structured_data_pipeline | 7 | 28.6% | 42.9% | observe_act_loop (4), structured_data_pipeline (2), plan_retrieve_synthesize (1) |

## Top-1 Misses

- 007 Manus: expected ['autonomous_loop'], got ['observe_act_loop', 'autonomous_loop']
- 008 Intercom Fin: expected ['guarded_business_workflow'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 009 Decagon: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 010 Lindy: expected ['guarded_business_workflow'], got ['observe_act_loop']
- 014 Jasper Agents: expected ['guarded_business_workflow'], got ['structured_data_pipeline', 'observe_act_loop']
- 015 PandasAI: expected ['structured_data_pipeline'], got ['observe_act_loop']
- 021 Harvey: expected ['guarded_business_workflow'], got ['plan_retrieve_synthesize', 'observe_act_loop']
- 022 Claygent / Clay: expected ['guarded_business_workflow'], got ['structured_data_pipeline', 'plan_retrieve_synthesize']
- 035 Sierra: expected ['guarded_business_workflow'], got ['observe_act_loop']
- 036 Ada AI Agent: expected ['guarded_business_workflow'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 037 Zendesk AI Agents: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 038 Forethought AI Agent: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 040 Notion AI: expected ['rag_tool_workflow_platform'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 041 Limitless: expected ['observe_act_loop'], got ['structured_data_pipeline', 'observe_act_loop']
- 044 Phind: expected ['observe_act_loop'], got ['plan_retrieve_synthesize', 'observe_act_loop']
- 045 SciSpace Copilot: expected ['plan_retrieve_synthesize'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 046 Lex: expected ['guarded_business_workflow'], got ['observe_act_loop']
- 047 Sudowrite: expected ['guarded_business_workflow'], got ['observe_act_loop']
- 048 Julius: expected ['structured_data_pipeline'], got ['observe_act_loop', 'plan_retrieve_synthesize']
- 050 CoCounsel: expected ['guarded_business_workflow'], got ['plan_retrieve_synthesize', 'observe_act_loop']
- 054 HyperWrite: expected ['guarded_business_workflow'], got ['observe_act_loop']
- 055 Copy.ai GTM AI: expected ['guarded_business_workflow'], got ['structured_data_pipeline', 'guarded_business_workflow', 'observe_act_loop']
- 056 Anyword: expected ['guarded_business_workflow'], got ['observe_act_loop', 'structured_data_pipeline']
- 057 Hex Magic AI: expected ['structured_data_pipeline'], got ['observe_act_loop']
- 059 Defog.ai: expected ['structured_data_pipeline'], got ['plan_retrieve_synthesize', 'observe_act_loop']
- 060 Outerbase EZQL: expected ['structured_data_pipeline'], got ['observe_act_loop', 'structured_data_pipeline']
- 065 Spellbook: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 066 Hippocratic AI: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 067 Glass Health: expected ['guarded_business_workflow'], got ['plan_retrieve_synthesize', 'observe_act_loop']
- 068 11x.ai Alice: expected ['guarded_business_workflow'], got ['observe_act_loop', 'structured_data_pipeline']
- 069 Artisan Ava: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 070 Mercor: expected ['guarded_business_workflow'], got ['observe_act_loop', 'structured_data_pipeline']
- 071 Paradox Olivia: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 073 Pry Financial: expected ['guarded_business_workflow'], got ['observe_act_loop', 'structured_data_pipeline']
- 074 EliseAI: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 075 Structurely: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 077 Cresta AI Agent: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 078 Kustomer AI Agents: expected ['guarded_business_workflow'], got ['observe_act_loop', 'guarded_business_workflow']
- 087 Haystack: expected ['rag_tool_workflow_platform'], got ['structured_data_pipeline', 'rag_tool_workflow_platform']
- 088 Semantic Kernel: expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'multi_agent_graph_runtime']
- 089 PydanticAI: expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'structured_data_pipeline']
- 091 Qwen-Agent: expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'plan_retrieve_synthesize', 'rag_tool_workflow_platform']
- 092 XAgent: expected ['multi_agent_graph_runtime'], got ['observe_act_loop', 'autonomous_loop']
