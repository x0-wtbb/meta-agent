# Meta-Agent Architecture Advisor

An agent architecture advisor that recommends design patterns from your requirements, validated against 100 real-world agent cases with a transparent evaluation methodology.

This is not a generic business-label classifier. The advisor first reasons about architecture shape, then returns a specification that can be handed to an implementation agent or used as an architecture review checklist.

## Quick Start

```bash
git clone <repo>
cd <repo>
pip install -r requirements.txt
```

Set your API key:

```bash
export DEEPSEEK_API_KEY=your_key_here
```

You can also store the key in `.deepseek_api_key`; that file is ignored by git.

Run the advisor:

```bash
python advisor.py
```

You'll be prompted to describe the agent you want to build. The advisor will analyze your requirements, ask clarifying questions if needed, and output a complete architecture specification.

The advisor returns JSON with:

- `architectural_analysis`: how it interprets control flow, task boundary, IO, tools, state, failure modes, and human review.
- `candidate_combinations`: possible full architecture combinations, including base pattern, modifiers, and key module choices.
- `clarifying_questions`: questions that change the architecture, not generic product questions.
- `tentative_specification` or `final_specification`: the implementation-facing spec.
- `anti_patterns`: risks that must be handled.

## Saving The Specification

At the end of an interactive session, the advisor asks:

```bash
Save this specification? [Y/n]
```

If you accept, it writes both machine-readable JSON and human-readable Markdown to `./specs/spec_<timestamp>.json` and `./specs/spec_<timestamp>.md`.

## Scripted One-Shot Mode

For automation or evaluation, you can still pass a requirement directly:

```bash
python advisor.py "We need an invoice review agent. It extracts invoice fields from PDFs, matches purchase orders, flags exceptions, and exports an Excel report."
```

This prints the same human-readable architecture summary and exits.

For scripts, print only the selected specification JSON:

```bash
python advisor.py --quiet "We need an invoice review agent..."
```

For debugging, include the advisor's internal analysis and candidate combinations:

```bash
python advisor.py --verbose "We need an invoice review agent..."
```

## Model Provider

DeepSeek is the default provider. You can override the default model with:

```bash
export DEEPSEEK_MODEL=deepseek-chat
```

Anthropic is still supported if you prefer it:

```bash
export ADVISOR_PROVIDER=anthropic
export ANTHROPIC_API_KEY=your_key_here
export ANTHROPIC_MODEL=claude-sonnet-4-5
```

## Using The Specification

A `final_specification` or `tentative_specification` is meant to be reused in three ways:

- Paste it into Cursor, Claude Code, or another coding agent as the architecture contract.
- Use `engineering_constraints` as the implementation checklist.
- Use `anti_patterns` as review gates before shipping.

For example, if the output says:

```json
{
  "base_pattern": "structured_data_pipeline",
  "modifiers": [{"name": "guarded"}],
  "key_modules": [
    {"name": "pipeline_output_mode", "choice": "review_queue"},
    {"name": "threshold_source", "choice": "human_configured_rules"}
  ]
}
```

then an implementation should be a fixed batch pipeline with a human review queue, versioned rules, row-level status, audit logs, and no automatic final decision.

## Reverse-Case Evaluation

Run the evaluator against the 100-case database:

```bash
python3 reverse_case_eval.py --workers 4
```

It creates:

- `reverse_case_eval_results.jsonl`
- `reverse_case_eval_report.md`

The evaluator derives case prompts from the case cards without passing the known `control_flow` field to the advisor, then compares the recommended base architecture against case-aware ground truth. Some framework and data-analysis cases have multiple valid base patterns.

## Evaluation Results

We evaluated the advisor against 100 real-world agent cases collected from open-source projects and production deployments. Initial Top-1 match against hand-clustered ground truth was 57%.

Mismatch analysis revealed structural issues in the initial labels:

- `guarded_business_workflow` was originally treated as a base architecture pattern, but is better modeled as a `guarded` modifier that can apply to several base patterns.
- Data-analysis and text-to-SQL cases are not always `structured_data_pipeline`; many are feedback-driven `observe_act_loop` systems.
- Framework-class cases such as Semantic Kernel, PydanticAI, Mastra, and Qwen-Agent can support multiple architecture patterns, so single-label ground truth is too strict.

After correcting the taxonomy and using multi-valid ground truth where appropriate, Top-1 is 95% and Top-2 is 98%.

Important caveat: the 95% number reflects consistency with a refined taxonomy, not raw agreement with initial human intuition. We consider that more meaningful for this advisor, but it should be interpreted as a taxonomy-refined evaluation.

Detailed diagnostics:

- `reverse_case_eval_report.md`
- `reverse_case_eval_report_after_guarded_fix.md`
- `structured_pipeline_diagnostic_report.md`
- `evaluation/taxonomy_fix_guarded.md`
- `evaluation/BASELINES.md`
