# Known Issues

## P-06 RAG Workspace vs Platform Boundary

Some workspace-embedded knowledge assistants look like `observe_act_loop` or `plan_retrieve_synthesize` from the user's perspective, while the business pattern originally grouped them with RAG workflow platforms.

Examples:

- Notion AI can look like a workspace observe-act assistant rather than a reusable RAG workflow platform.
- Haystack-like developer frameworks can look like `structured_data_pipeline` or `rag_tool_workflow_platform` depending on whether the request emphasizes pipeline composition or platform reuse.

Status: recorded for later. Do not broaden `rag_tool_workflow_platform` until more cases or user feedback justify a taxonomy change.

Good first diagnostic:

- Inspect P-06 misses.
- Decide whether the right fix is case-level multi-valid labels, a new module for workspace embedding, or a narrower platform definition.

## P-10 Autonomous Loop vs Observe-Act Loop Boundary

The boundary between `autonomous_loop` and `observe_act_loop` is a gradient, not a hard line.

`autonomous_loop` usually has:

- open-ended goals
- self-decomposed sub-tasks
- explicit budget, loop, and no-progress caps
- agent-owned task queue state

`observe_act_loop` usually has:

- a better-defined task
- externally triggered termination
- a constrained action space
- direct feedback after each action

Cases like Manus or AutoGPT may legitimately fit either, depending on whether the request emphasizes open-ended autonomy or iterative tool execution.

Status: recorded for later. Avoid forcing a false precision boundary unless more real user failures cluster here.
