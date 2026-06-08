# AgentSpec Advisor / 智能体规格顾问

A case-backed architecture advisor for designing AI agents.

一个基于真实案例库的智能体架构顾问：你描述想做的 agent，它输出一份可以交给工程师或代码 agent 的架构规格。

Repository / 仓库：`x0-wtbb/meta-agent`

## What It Does / 它做什么

AgentSpec Advisor helps you decide **what kind of agent architecture to build before writing code**.

AgentSpec Advisor 帮你在写代码之前先判断：这个 agent 到底应该设计成什么架构。

Given a natural-language requirement, it recommends:

输入一段自然语言需求后，它会推荐：

- **Base pattern / 主架构模式**：for example `structured_data_pipeline`, `observe_act_loop`, `plan_retrieve_synthesize`, `multi_agent_graph_runtime`, `autonomous_loop`, or `rag_tool_workflow_platform`
- **Modifiers / 架构修饰**：for example `guarded`, `calibrated`, or `sandboxed`
- **Key module choices / 关键模块选择**：missing-info handling, threshold source, observation channel, output mode, termination policy, etc.
- **Engineering constraints / 工程约束**：what must be implemented for the architecture to be safe and usable
- **Anti-patterns / 反模式**：failure modes to avoid before shipping

It is not a code generator. It is an architecture decision tool.

它不是代码生成器，而是一个架构决策工具。

## Why This Exists / 为什么需要它

Many agent projects fail because the architecture is wrong from the start.

很多 agent 项目失败，不是因为模型不够强，而是因为一开始架构就选错了。

Common mistakes:

常见错误包括：

- Building a fixed batch workflow as an open-ended autonomous loop  
  把固定批处理流程做成开放式自主循环
- Shipping high-risk decisions without review gates or audit logs  
  高风险决策没有人工审核和审计日志
- Treating browser/GUI automation like a clean API integration  
  把浏览器/GUI 自动化误当成稳定 API 集成
- Confusing a RAG/workflow platform with a one-off retrieval answer  
  把 RAG/工作流平台和一次性检索问答混在一起

This project turns 100 real-world agent products and frameworks into a practical advisor for architecture selection.

这个项目把 100 个真实 agent 产品和框架案例整理成一个可用的架构选择顾问。

## Quick Start / 快速开始

```bash
git clone https://github.com/x0-wtbb/meta-agent.git
cd meta-agent
pip install -r requirements.txt
```

Set your DeepSeek API key:

设置 DeepSeek API key：

```bash
export DEEPSEEK_API_KEY=your_key_here
```

Run the interactive advisor:

启动交互式顾问：

```bash
python advisor.py
```

You will be prompted to describe the agent you want to build. If the architecture is ambiguous, the advisor asks a small number of high-information questions with A/B/C/D options.

它会提示你描述想构建的 agent。如果架构还不明确，它会用 A/B/C/D 选项问几个高信息量问题。

## Example / 示例

```bash
python advisor.py "We need an invoice review agent. It extracts invoice fields from PDFs, matches purchase orders, flags exceptions, and exports an Excel report."
```

Example output shape:

输出大致长这样：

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

When complete, it prints a recommended architecture summary and can save both JSON and Markdown specs.

完成后，它会输出推荐架构，并可保存 JSON 和 Markdown 两种规格文件。

## Saved Specs / 保存规格

At the end of an interactive session, the advisor asks:

交互会话结束时会询问：

```bash
Save this specification? [Y/n]
```

If accepted, it writes:

如果保存，会生成：

- `./specs/spec_<timestamp>.json` for tools and future automation  
  给程序和后续自动化使用
- `./specs/spec_<timestamp>.md` for humans, teams, PR descriptions, and design docs  
  给人、团队、PR 描述和设计文档使用

The `specs/` directory is ignored by git.

`specs/` 目录默认不会提交到 git。

## CLI Modes / 命令行模式

Interactive mode / 交互模式：

```bash
python advisor.py
```

Readable one-shot mode / 可读的一次性输出：

```bash
python advisor.py "Design a resume screening agent for HR review."
```

Quiet mode for scripts / 脚本用的安静模式：

```bash
python advisor.py --quiet "Design a resume screening agent for HR review."
```

Verbose mode for debugging / 调试用详细模式：

```bash
python advisor.py --verbose "Design a resume screening agent for HR review."
```

`--quiet` prints only the selected specification JSON. `--verbose` includes internal architecture analysis, candidate combinations, and clarifying questions.

`--quiet` 只输出选中的 spec JSON；`--verbose` 会额外显示架构分析、候选组合和澄清问题。

## Model Providers / 模型提供方

DeepSeek is the default provider:

默认使用 DeepSeek：

```bash
export DEEPSEEK_API_KEY=your_key_here
export DEEPSEEK_MODEL=deepseek-chat
```

Anthropic is also supported:

也支持 Anthropic：

```bash
export ADVISOR_PROVIDER=anthropic
export ANTHROPIC_API_KEY=your_key_here
export ANTHROPIC_MODEL=claude-sonnet-4-5
```

Do not commit API keys. Environment variables are recommended for public use.

不要提交 API key。公开使用时推荐通过环境变量配置。

## Evaluation / 评估

The advisor was evaluated against 100 real-world agent cases collected from open-source projects and production deployments.

这个顾问使用 100 个真实 agent 案例做过反向评估，这些案例来自开源项目和生产产品。

Run the evaluator:

运行评估：

```bash
python reverse_case_eval.py --workers 4
```

Current taxonomy-refined results:

当前基于修正后 taxonomy 的结果：

- Top-1 architecture match: 95%
- Top-2 architecture match: 98%

Important caveat: these numbers measure consistency with a refined taxonomy, not raw agreement with the first hand-clustered labels.

重要说明：这个数字衡量的是和修正后 taxonomy 的一致性，不是和第一版人工聚类标签的原始一致性。

See:

参考：

- `reverse_case_eval_report.md`
- `evaluation/BASELINES.md`
- `KNOWN_ISSUES.md`

## Repository Map / 仓库结构

- `advisor.py`: CLI advisor, model calls, interactive loop, output rendering, spec saving  
  CLI 顾问、模型调用、交互循环、输出渲染、规格保存
- `architecture_patterns.yaml`: base architecture pattern taxonomy  
  主架构模式分类
- `architecture_modifiers.yaml`: cross-cutting modifiers  
  跨架构修饰项
- `architecture_modules.yaml`: implementation-changing module choices and discriminating questions  
  会改变实现路径的模块选择和澄清问题
- `anti_patterns.yaml`: anti-pattern library used as review gates  
  反模式库，用作评审关卡
- `patterns/`: 13 business/product pattern clusters  
  13 类业务/产品模式
- `agents_db_full_100.yaml`: 100 real-world agent cases  
  100 个真实 agent 案例
- `reverse_case_eval.py`: reverse-case evaluation harness  
  反向案例评估脚本
- `evaluation/`: baseline and taxonomy diagnostic notes  
  baseline 和 taxonomy 诊断记录

## Current Boundaries / 当前边界

This is a CLI tool and research-backed advisor, not a hosted service.

这是一个 CLI 工具和研究型架构顾问，不是托管服务。

It intentionally does not include:

当前刻意不包含：

- web UI / 网页界面
- telemetry / 使用数据上报
- plugin marketplace / 插件市场
- full i18n / 完整国际化系统
- automatic code generation / 自动代码生成

The goal is narrow: help people choose the right agent architecture before they build.

目标很窄：在真正开工之前，帮助用户选对 agent 架构。

## License / 许可证

MIT License. See `LICENSE`.

MIT 许可证，见 `LICENSE`。
