# Meta-Agent Architecture Advisor

A case-backed architecture advisor for designing AI agents.

Describe the agent you want to build, and this tool recommends an implementation-facing architecture: base pattern, modifiers, key module choices, engineering constraints, and anti-patterns to avoid.

It is not a generic business-label classifier and it does not jump straight to code generation. It first reasons about the shape of the agent: control flow, task boundary, inputs/outputs, tool use, state, failure modes, and human review.

## Why This Exists

Many agent projects fail before implementation starts because the architecture is wrong:

- A fixed batch workflow is built as an open-ended autonomous loop.
- A high-risk decision tool ships without review gates or audit logs.
- A browser/GUI automation task is treated like a clean API integration.
- A RAG/workflow platform is confused with a one-off retrieval answer.

This project turns a database of 100 real-world agent products and frameworks into a practical design advisor.

## What It Recommends

The advisor produces a three-layer architecture specification:

- **Base pattern**: the top-level control-flow shape, such as `structured_data_pipeline`, `observe_act_loop`, `plan_retrieve_synthesize`, `multi_agent_graph_runtime`, `autonomous_loop`, or `rag_tool_workflow_platform`.
- **Modifiers**: cross-cutting architecture constraints such as `guarded`, `calibrated`, or `sandboxed`.
- **Key modules**: implementation-changing choices such as missing-information handling, threshold source, observation channel, output mode, and termination policy.

It also returns anti-patterns as review gates before implementation.

## Quick Start

```bash
git clone https://github.com/x0-wtbb/meta-agent.git
cd meta-agent
pip install -r requirements.txt
```

Set your DeepSeek API key:

```bash
export DEEPSEEK_API_KEY=your_key_here
```

Run the interactive advisor:

```bash
python advisor.py
```

You will be prompted to describe the agent you want to build. If the architecture is ambiguous, the advisor asks a small number of high-information questions with A/B/C/D options.

## Example

```bash
python advisor.py "We need an invoice review agent. It extracts invoice fields from PDFs, matches purchase orders, flags exceptions, and exports an Excel report."
```

Example output shape:

```text
========================================================================
  REFINEMENT NEEDED
========================================================================

  Current best guess (if you skip all questions):
    structured_data_pipeline
    default assumptions: threshold_source=human_configured_rules,
    information_completion=flag_and_continue,
    pipeline_output_mode=table_or_report_artifact

  To refine, please answer 1-3 questions. Press Enter to skip
  any question and accept the default.
```

When complete, the advisor prints a recommended architecture summary and can save both JSON and Markdown specs.

## Saving Specs

At the end of an interactive session, the advisor asks:

```bash
Save this specification? [Y/n]
```

If accepted, it writes:

- `./specs/spec_<timestamp>.json` for tools and future automation
- `./specs/spec_<timestamp>.md` for humans, teams, PR descriptions, and design docs

The `specs/` directory is ignored by git.

## CLI Modes

Interactive mode:

```bash
python advisor.py
```

Readable one-shot mode:

```bash
python advisor.py "Design a resume screening agent for HR review."
```

Quiet mode for scripts:

```bash
python advisor.py --quiet "Design a resume screening agent for HR review."
```

Verbose mode for debugging:

```bash
python advisor.py --verbose "Design a resume screening agent for HR review."
```

`--quiet` prints only the selected specification JSON. `--verbose` includes internal architecture analysis, candidate combinations, and clarifying questions.

## Model Providers

DeepSeek is the default provider:

```bash
export DEEPSEEK_API_KEY=your_key_here
export DEEPSEEK_MODEL=deepseek-chat
```

Anthropic is also supported:

```bash
export ADVISOR_PROVIDER=anthropic
export ANTHROPIC_API_KEY=your_key_here
export ANTHROPIC_MODEL=claude-sonnet-4-5
```

Do not commit API keys. The repo ignores `.deepseek_api_key` for local development, but environment variables are recommended for public use.

## Evaluation

The advisor was evaluated against 100 real-world agent cases collected from open-source projects and production deployments.

Run the reverse-case evaluator:

```bash
python reverse_case_eval.py --workers 4
```

Current taxonomy-refined results:

- Top-1 architecture match: 95%
- Top-2 architecture match: 98%

Important caveat: these numbers measure consistency with a refined taxonomy, not raw agreement with the first hand-clustered labels. Several mismatches exposed taxonomy problems, such as `guarded` being better modeled as a modifier rather than a base pattern.

See:

- `reverse_case_eval_report.md`
- `evaluation/BASELINES.md`
- `KNOWN_ISSUES.md`

## Repository Map

- `advisor.py`: CLI advisor, model calls, interactive loop, output rendering, spec saving
- `architecture_patterns.yaml`: base architecture pattern taxonomy
- `architecture_modifiers.yaml`: cross-cutting modifiers
- `architecture_modules.yaml`: implementation-changing module choices and discriminating questions
- `anti_patterns.yaml`: anti-pattern library used as review gates
- `patterns/`: 13 business/product pattern clusters
- `agents_db_full_100.yaml`: 100 real-world agent cases
- `reverse_case_eval.py`: reverse-case evaluation harness
- `evaluation/`: baseline and taxonomy diagnostic notes

## Current Boundaries

This is a CLI tool and research-backed advisor, not a hosted service.

It intentionally does not include:

- a web UI
- telemetry
- plugin marketplace
- full i18n
- automatic code generation

Those may be useful later, but the current goal is narrower: help people choose the right agent architecture before they build.

## License

No license has been added yet.
