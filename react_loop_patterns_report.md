# ReAct Loop Patterns Report

Checked on 2026-06-02 with GitHub repository metadata and source files read through the GitHub API.

Selection note: the main sample favors maintained, framework-light Python files under 500 LOC. Two entries are marked `boundary` because they are native tool-use implementations but not full multi-step ReAct loops. Excluded examples included LangChain/LangGraph-based generators, files over 500 LOC, or repos whose last push was older than the requested maintenance window.

## Implementation Inventory

```yaml
implementations:
  - repo: https://github.com/Siyaovo/function-calling-demo
    sample_type: core
    stars: 0
    file_path: agent.py
    lines_of_code: 134
    sdk_used: anthropic
    loop_structure:
      max_steps_default: 8
      termination_logic: "response.stop_reason == end_turn; unexpected stop_reason returns an explicit error; max iterations returns schema-warning string"
      message_history_pattern: "messages starts with one user message; append assistant response.content; append one user message containing all tool_result blocks"
    tool_handling:
      parallel_tool_calls: "yes, dispatches every tool_use block in the response sequentially and returns them in one user turn"
      error_handling: "SDK/auth/connection/API errors return user-visible strings; tool errors are handled by run_tool; max-loop implies bad schema"
      tool_result_format: "Anthropic tool_result blocks with tool_use_id and string content"
    edge_cases_handled:
      - "missing SDK or ANTHROPIC_API_KEY"
      - "unexpected stop_reason"
      - "relative-date queries must call get_today_date"
      - "tool empty/error result should not be retried with same input"
    notable_design_choice:
      - "The loop is intentionally plain: no framework, no orchestration library, only API primitive plus dispatcher."

  - repo: https://github.com/geovime1977/sql-analytics-agent
    sample_type: core
    stars: 0
    file_path: sql_agent.py
    lines_of_code: 277
    sdk_used: anthropic
    loop_structure:
      max_steps_default: 8
      termination_logic: "end_turn returns first text block; tool_use continues; max_turns returns fallback"
      message_history_pattern: "Anthropic messages list; assistant response.content preserved, then user tool_result list appended"
    tool_handling:
      parallel_tool_calls: "yes, loops over all tool_use blocks"
      error_handling: "SQL exceptions, unknown tools, and non-SELECT attempts return JSON error strings to the model"
      tool_result_format: "tool_result block list with raw JSON string content"
    edge_cases_handled:
      - "only SELECT SQL allowed"
      - "query result capped at 50 rows"
      - "unknown tool returns structured error"
      - "SQL execution errors return structured error"
    notable_design_choice:
      - "A concrete analytics/RAG-like agent with schema exploration before query execution."

  - repo: https://github.com/pabloj93/whatsapp-clinic-agent
    sample_type: core
    stars: 1
    file_path: backend/app/services/agent.py
    lines_of_code: 179
    sdk_used: anthropic
    loop_structure:
      max_steps_default: 5
      termination_logic: "any stop_reason other than tool_use returns last_text or fallback; loop cap logs warning"
      message_history_pattern: "loads persisted phone-scoped history, saves user turn first, saves assistant blocks and tool_result blocks every iteration"
    tool_handling:
      parallel_tool_calls: "yes, executes each tool_use block and returns all results in one user message"
      error_handling: "Anthropic APIError degrades to short WhatsApp fallback; tool layer is expected to return structured errors"
      tool_result_format: "Anthropic tool_result blocks saved as role=user"
    edge_cases_handled:
      - "persistent conversation replay"
      - "preserves earlier assistant text when later end_turn is empty"
      - "omits tools=[] when no tools are registered"
      - "phone-scoped tool context"
      - "medical-advice/handoff safety boundary in prompt and tools"
    notable_design_choice:
      - "Production-shaped loop: RAG, memory persistence, bounded iterations, WhatsApp fallback, and functional eval harness."

  - repo: https://github.com/yerramsettianish0427/autonomous-doc-agent
    sample_type: core
    stars: 0
    file_path: agent.py
    lines_of_code: 283
    sdk_used: anthropic
    loop_structure:
      max_steps_default: 25
      termination_logic: "end_turn prints final text; tool_use continues; loop ends after max_iter"
      message_history_pattern: "single messages list accumulates assistant content blocks and user tool_result blocks"
    tool_handling:
      parallel_tool_calls: "yes, dispatches all tool_use blocks in one iteration"
      error_handling: "file-not-found and SyntaxError return JSON error payloads; unknown tool returns JSON error"
      tool_result_format: "Anthropic tool_result blocks with JSON strings"
    edge_cases_handled:
      - "AST SyntaxError converted into structured FileInfo"
      - "missing project files return JSON error"
      - "tracks token usage, docs written, tool calls, elapsed time, estimated cost"
    notable_design_choice:
      - "Uses tool calls for an end-to-end code documentation task, including write_doc side effects."

  - repo: https://github.com/medright/mac_computer_use_v1
    sample_type: core
    stars: 8
    file_path: loop.py
    lines_of_code: 409
    sdk_used: anthropic
    loop_structure:
      max_steps_default: "none; while True"
      termination_logic: "returns when no tool_result_content is produced"
      message_history_pattern: "append assistant beta content blocks; append role=user beta tool_result blocks; serialize conversation_history.json"
    tool_handling:
      parallel_tool_calls: "yes, iterates every tool_use block"
      error_handling: "ToolResult.error becomes tool_result is_error=true; broad exception path exists around loop"
      tool_result_format: "Anthropic beta tool_result block with text and optional image blocks"
    edge_cases_handled:
      - "rate-limit waiting"
      - "image pruning to keep only recent screenshots"
      - "base64 image tool results"
      - "conversation serialization for non-string content blocks"
      - "macOS/Safari-specific system prompt"
    notable_design_choice:
      - "Adapts Anthropic computer-use loop to a local Mac GUI setting with screenshot and bash/editor tools."

  - repo: https://github.com/zscole/gru
    sample_type: core
    stars: 218
    file_path: src/gru/agent.py
    lines_of_code: 340
    sdk_used: anthropic
    loop_structure:
      max_steps_default: 10
      termination_logic: "stop_reason == tool_use continues; otherwise final response; max loop returns stuck message"
      message_history_pattern: "conversation object stores user, assistant content blocks, and tool result blocks"
    tool_handling:
      parallel_tool_calls: "yes, executes all response.tool_uses sequentially"
      error_handling: "Claude API errors return user-facing apology; tool results are JSON-dumped"
      tool_result_format: "Anthropic tool_result blocks inside conversation state"
    edge_cases_handled:
      - "conversation/channel scoping"
      - "memory, preferences, proactive context injected before loop"
      - "final markdown stripped before returning to chat channel"
    notable_design_choice:
      - "Separates SDK adapter (`claude.py`) from the actual agent loop (`agent.py`)."

  - repo: https://github.com/prutxvi/cybersentry
    sample_type: core
    stars: 99
    file_path: agent.py
    lines_of_code: 414
    sdk_used: openai
    loop_structure:
      max_steps_default: 20
      termination_logic: "no tool_calls means final report; max steps prints warning"
      message_history_pattern: "OpenAI messages with system/user, assistant message containing tool_calls, then role=tool messages"
    tool_handling:
      parallel_tool_calls: "no; reconstructs streamed multiple tool calls but executes only the first due model limitation"
      error_handling: "bad JSON args become {}; unknown tool returns string; skipped parallel calls get a tool message"
      tool_result_format: "OpenAI role=tool messages with tool_call_id"
    edge_cases_handled:
      - "streaming partial tool_call reconstruction"
      - "tool_choice required"
      - "first-tool-only limitation for Llama on NVIDIA NIM"
      - "progress table and report file"
    notable_design_choice:
      - "Security scanner loop treats the agent run as a fixed-phase assessment with progress visualization."

  - repo: https://github.com/lazyFrogLOL/Harness_Engineering
    sample_type: core
    stars: 122
    file_path: agents.py
    lines_of_code: 446
    sdk_used: openai
    loop_structure:
      max_steps_default: 500
      termination_logic: "no tool calls after middleware pre_exit, finish_reason stop, length handling, or max iterations"
      message_history_pattern: "messages list starts with system prompt; assistant tool_calls preserved; tool messages appended by id; context may be compacted/reset"
    tool_handling:
      parallel_tool_calls: "configurable; default off, optional parallel_tool_calls=true"
      error_handling: "rate limits backoff; server JSON parse errors trigger model nudge; bad JSON arguments become tool error messages"
      tool_result_format: "OpenAI role=tool messages with tool_call_id and result string"
    edge_cases_handled:
      - "context compaction and checkpoint reset"
      - "detects text-only planning instead of tool execution and nudges model"
      - "handles length-truncated responses differently depending on parsed tool calls"
      - "post-tool middleware injection only after last parallel tool call"
      - "trace events never break the agent"
    notable_design_choice:
      - "Most production-like loop in this sample: observability, context lifecycle, middleware hooks, and weak-model recovery."

  - repo: https://github.com/Flexibility06/medical-imaging-ta-agent
    sample_type: core
    stars: 2
    file_path: agent/chat_engine.py
    lines_of_code: 337
    sdk_used: openai
    loop_structure:
      max_steps_default: 10
      termination_logic: "no tool_calls returns assistant content; max_tool_calls returns simplification error"
      message_history_pattern: "system + bounded history + user; assistant tool_calls and role=tool messages stored in history"
    tool_handling:
      parallel_tool_calls: "yes, executes all tool_calls"
      error_handling: "LLMError returns failure response; JSON decode failure becomes {}; tool exceptions become error text"
      tool_result_format: "OpenAI role=tool messages with tool_call_id and tool name"
    edge_cases_handled:
      - "empty input rejected"
      - "history truncation avoids cutting assistant tool_calls from following tool messages"
      - "sequential_thinking tool state reset per query"
      - "tool status UI and call duration logging"
    notable_design_choice:
      - "Teaching-assistant loop with RAG/tools and history integrity guard for tool-call pairs."

  - repo: https://github.com/embedded-piyopiyo/dev-ai-agent
    sample_type: core_minimal
    stars: 0
    file_path: agent.py
    lines_of_code: 65
    sdk_used: anthropic
    loop_structure:
      max_steps_default: "none; while True"
      termination_logic: "stop_reason != tool_use returns first text block"
      message_history_pattern: "mutates caller-provided messages list by appending assistant and user tool_result messages"
    tool_handling:
      parallel_tool_calls: "yes, processes all tool_use blocks"
      error_handling: "delegated to execute_tool; no loop cap"
      tool_result_format: "Anthropic tool_result list"
    edge_cases_handled:
      - "system prompt loaded from file"
      - "caller retains conversation history by reference"
    notable_design_choice:
      - "Tiny but non-toy dev-agent loop with file/bash tools and tests; useful as the irreducible Anthropic pattern."

  - repo: https://github.com/EmanMiller/srnd-campaign-engine-py
    sample_type: boundary_forced_tool_schema
    stars: 0
    file_path: src/srnd_engine/ai/client.py
    lines_of_code: 255
    sdk_used: anthropic
    loop_structure:
      max_steps_default: "max_retries, not ReAct steps"
      termination_logic: "forced tool_choice must return one tool_use block; Pydantic validation success ends; validation failure retries"
      message_history_pattern: "single user message rewritten with validation feedback; not a tool-result conversation loop"
    tool_handling:
      parallel_tool_calls: "no; expects exactly one forced tool"
      error_handling: "SDK errors return invalid result; no tool_use and schema validation errors retry with explicit nudge"
      tool_result_format: "no tool_result; tool input is treated as structured output"
    edge_cases_handled:
      - "model returns prose despite forced tool_choice"
      - "schema validation retry"
      - "cost, latency, token, retry metadata"
    notable_design_choice:
      - "Useful boundary pattern for structured generation, not a standard ReAct loop."

  - repo: https://github.com/distil-labs/distil-gitara
    sample_type: boundary_one_shot_tool_call
    stars: 30
    file_path: src/gitara/model_client.py
    lines_of_code: 495
    sdk_used: openai
    loop_structure:
      max_steps_default: 1
      termination_logic: "tool_choice required; exactly one tool_call is expected"
      message_history_pattern: "builds prompt messages once; does not feed tool result back to model"
    tool_handling:
      parallel_tool_calls: "no; valid response must have exactly one tool call"
      error_handling: "missing/surplus tool calls raise RuntimeError"
      tool_result_format: "tool_call dict returned to caller for external execution"
    edge_cases_handled:
      - "validates exactly one tool call"
      - "JSON arguments parsed before returning"
    notable_design_choice:
      - "A small git function-calling agent, but closer to constrained tool selection than ReAct."
```

## Section 1: 主流写法

这些写法在主样本中出现率达到或接近 70%，可以作为 `react_loop.py.j2` 的标准范式。

1. **显式 `messages` 历史是 loop 的核心状态。**  
   标准顺序是：用户消息 → LLM 响应 → 保存 assistant 消息 → 执行工具 → 保存 tool result → 再次调用 LLM。Anthropic 用 `assistant content blocks + user tool_result blocks`；OpenAI 用 `assistant tool_calls + role=tool messages`。所有核心样本都保留 tool call id。

2. **终止条件来自模型协议，而不是 prompt 文本。**  
   Anthropic 样本主要看 `stop_reason == "end_turn"` 或 `!= "tool_use"`；OpenAI 样本主要看 `message.tool_calls` 是否为空、`finish_reason == "stop"`。不要用“Final Answer:”这种旧 ReAct prompt 标记作为主终止条件。

3. **必须有 loop cap。**  
   多数实现有 `max_turns/max_iterations/max_tool_calls/MAX_STEPS`。常见默认值是 5、8、10、20、25。没有上限的电脑使用 loop 是少数，而且风险较高。模板默认建议 `max_steps=8`，让调用方可覆盖。

4. **同一轮的多个 tool calls 应该一次性回传。**  
   Anthropic 标准是把多个 `tool_result` 放在同一个 role=user 消息中；OpenAI 标准是为每个 `tool_call_id` 追加 role=tool 消息。即使工具顺序执行，也要保持同一轮的所有结果与 id 配对。

5. **工具错误尽量返回给模型，而不是直接 crash。**  
   干净实现会把 SQL 错误、未知工具、文件不存在、bad JSON、tool exception 变成 tool result/error content。SDK 鉴权、网络、API 错误则通常直接返回 fallback 或失败对象。

6. **工具 schema 每次 LLM 调用都随请求传入。**  
   没有样本依赖旧式 prompt-only tool list。工具定义使用 Anthropic `input_schema` 或 OpenAI `tools`/function calling schema。

7. **工具执行层要和 loop 分开。**  
   常见结构是 `agent.py` 负责 loop，`tools.py`/registry 负责 dispatch。这样模板里应该留 `{{ tool_dispatcher_import }}` 和 `{{ tool_schemas_expr }}` 占位。

8. **要记录或暴露至少一种可观测性信号。**  
   轻量实现打印工具名；更成熟实现记录 token、cost、duration、trace、tool call records、conversation history 或报告文件。模板至少应支持 `on_step/on_tool/on_error` hooks。

## Section 2: 分歧点

1. **Anthropic block protocol vs OpenAI role=tool protocol**

   - Anthropic: assistant 消息的 `content` 是 block list，里面可能同时有 text 和 tool_use；工具结果作为下一条 `role=user` 的 `tool_result` block list。
   - OpenAI: assistant 消息带 `tool_calls` 字段；每个工具结果作为 `role=tool` 消息，必须带 `tool_call_id`。
   - 模板建议：抽象成 `ToolRequest`/`ToolResult` dataclass，再分别渲染 provider-specific message。

2. **`tool_choice=auto` vs `tool_choice=required/forced`**

   - `auto` 适合真实 ReAct，模型可自行停止。
   - `required` 适合扫描器、结构化输出、固定阶段工作，但容易让模型过度调用工具。
   - forced single tool 更接近 structured output，不应混入标准 ReAct 的终止逻辑。

3. **并行 tool calls**

   - 多数 Anthropic loop 支持“一轮多个 tool_use，顺序执行后一起回传”。
   - OpenAI loop 有的支持所有 tool_calls，有的默认关闭 parallel_tool_calls，有的因模型能力限制只执行第一个。
   - 模板建议默认支持多 tool result，但提供 `allow_parallel_tool_calls` 和 `max_tool_calls_per_step`。

4. **错误恢复强度**

   - 最小实现：SDK 错误直接返回；tool 错误作为字符串。
   - 中等实现：bad JSON、unknown tool、empty result 回给模型。
   - 成熟实现：rate-limit backoff、JSON 截断 nudge、length truncation recovery、text-only planning nudge、context compact/reset。
   - 模板建议默认覆盖中等错误，成熟恢复作为可插拔 hooks。

5. **上下文管理**

   - 最小实现无限 append，适合短任务。
   - 产品实现持久化 history、截断 history、避免切断 tool_call/tool_result 对。
   - 编码/长任务实现还会 compact、checkpoint、reset。
   - 模板建议提供 `trim_messages()` hook，默认保持 tool pair integrity。

## Section 3: 边缘情况清单

写 `react_loop.py.j2` 时建议覆盖：

- API key 缺失、SDK 未安装、鉴权失败。
- API timeout、connection error、rate limit、5xx。
- 模型返回非预期 stop reason。
- 模型返回 prose 而不是 tool call，尤其用户明确要求执行时。
- 模型在 `tool_choice=required` 下仍未返回 tool_use。
- OpenAI streamed tool_call 的 name/arguments 分块到达，需要重组。
- tool call arguments 不是合法 JSON。
- tool name 未注册。
- 工具函数抛异常。
- 工具返回空结果或错误结果，不要用同一参数无限重试。
- 同一轮多个 tool calls 的顺序和 id 配对。
- 模型/工具不支持 parallel tool calls，需要限制为第一个或串行。
- max steps 达到后要返回明确状态。
- `finish_reason == length` 或输出截断。
- 工具结果过大，需要截断、摘要或 offload。
- 图片/screenshot/base64 结果会膨胀上下文。
- 历史裁剪不能切断 assistant tool_calls 与 tool result。
- 保留 tool_use 同轮里已经出现的 assistant text，避免后续空 end_turn 覆盖。
- 只读工具和写操作/副作用工具需要不同权限策略。
- SQL、shell、文件路径等工具需要安全 guardrail。
- token、cost、elapsed、tool_calls 统计。
- trace/log hook 不应让 agent 主流程 crash。

## Section 4: 推荐脚手架

下面骨架偏向 Anthropic/OpenAI 双 provider 的 Python 模板。目标是 200-300 行内给出一个可扩展起点，而不是完整框架。

```python
"""
{{ module_docstring | default("Framework-light ReAct loop template with native tool use.") }}

Generated from react_loop.py.j2.
Provider: {{ provider | default("anthropic") }}
"""

from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Literal, Protocol

{% if provider == "anthropic" %}
from anthropic import Anthropic, APIConnectionError, APIError, AuthenticationError
{% elif provider == "openai" %}
from openai import OpenAI, APIConnectionError, APIError, APITimeoutError, AuthenticationError
{% else %}
# Insert your SDK import here.
{% endif %}

{{ tool_dispatcher_import | default("# from tools import TOOL_SCHEMAS, dispatch_tool") }}


Provider = Literal["anthropic", "openai"]


@dataclass
class LoopConfig:
    provider: Provider = "{{ provider | default('anthropic') }}"
    model: str = os.environ.get("{{ model_env | default('LLM_MODEL') }}", "{{ model | default('claude-haiku-4-5-20251001') }}")
    max_steps: int = {{ max_steps | default(8) }}
    max_tokens: int = {{ max_tokens | default(2048) }}
    temperature: float = {{ temperature | default(0.2) }}
    allow_parallel_tool_calls: bool = {{ allow_parallel_tool_calls | default("True") }}
    max_tool_calls_per_step: int = {{ max_tool_calls_per_step | default(8) }}
    retry_api_errors: int = {{ retry_api_errors | default(2) }}
    trim_history_after: int = {{ trim_history_after | default(40) }}


@dataclass
class ToolRequest:
    id: str
    name: str
    arguments: dict[str, Any]
    raw: Any = None


@dataclass
class ToolResult:
    tool_call_id: str
    name: str
    content: str
    is_error: bool = False
    elapsed_ms: int = 0


@dataclass
class StepTrace:
    step: int
    stop_reason: str | None = None
    finish_reason: str | None = None
    assistant_text: str = ""
    tool_requests: list[ToolRequest] = field(default_factory=list)
    tool_results: list[ToolResult] = field(default_factory=list)
    error: str | None = None


@dataclass
class LoopResult:
    status: Literal["completed", "max_steps", "api_error", "tool_error", "unexpected_stop"]
    text: str
    messages: list[dict[str, Any]]
    trace: list[StepTrace]
    usage: dict[str, int] = field(default_factory=dict)


class ToolDispatcher(Protocol):
    def __call__(self, name: str, arguments: dict[str, Any]) -> str:
        ...


def default_on_step(trace: StepTrace) -> None:
    """Override in generated template if you want structured logging."""
    print(
        f"[react] step={trace.step} stop={trace.stop_reason or trace.finish_reason} "
        f"tools={[t.name for t in trace.tool_requests]} error={trace.error}"
    )


class {{ class_name | default("ReactAgent") }}:
    def __init__(
        self,
        *,
        system_prompt: str | None = None,
        tool_schemas: list[dict[str, Any]] | None = None,
        dispatch_tool: ToolDispatcher | None = None,
        config: LoopConfig | None = None,
        on_step: Callable[[StepTrace], None] = default_on_step,
    ) -> None:
        self.config = config or LoopConfig()
        self.system_prompt = system_prompt or {{ system_prompt_expr | default("SYSTEM_PROMPT") }}
        self.tool_schemas = tool_schemas if tool_schemas is not None else {{ tool_schemas_expr | default("TOOL_SCHEMAS") }}
        self.dispatch_tool = dispatch_tool or {{ dispatch_tool_expr | default("dispatch_tool") }}
        self.on_step = on_step
        self.client = self._build_client()

    def _build_client(self) -> Any:
        if self.config.provider == "anthropic":
            api_key = os.environ.get("{{ anthropic_key_env | default('ANTHROPIC_API_KEY') }}")
            if not api_key:
                raise RuntimeError("ANTHROPIC_API_KEY is not set")
            return Anthropic(api_key=api_key)
        if self.config.provider == "openai":
            api_key = os.environ.get("{{ openai_key_env | default('OPENAI_API_KEY') }}")
            if not api_key:
                raise RuntimeError("OPENAI_API_KEY is not set")
            kwargs: dict[str, Any] = {"api_key": api_key}
            base_url = os.environ.get("{{ openai_base_url_env | default('OPENAI_BASE_URL') }}")
            if base_url:
                kwargs["base_url"] = base_url
            return OpenAI(**kwargs)
        raise ValueError(f"Unsupported provider: {self.config.provider}")

    def run(self, user_input: str, *, history: list[dict[str, Any]] | None = None) -> LoopResult:
        if not user_input.strip():
            return LoopResult("completed", "", history or [], [], {})

        messages = list(history or [])
        messages.append({"role": "user", "content": user_input})

        trace: list[StepTrace] = []
        usage = {"input_tokens": 0, "output_tokens": 0}
        last_text = ""

        for step in range(1, self.config.max_steps + 1):
            messages = self.trim_messages(messages)
            step_trace = StepTrace(step=step)

            try:
                response = self._call_model(messages)
            except Exception as exc:
                step_trace.error = str(exc)
                trace.append(step_trace)
                self.on_step(step_trace)
                return LoopResult("api_error", self.api_fallback(exc), messages, trace, usage)

            self._accumulate_usage(response, usage)
            assistant_text, tool_requests, stop_value = self._parse_response(response)
            step_trace.assistant_text = assistant_text
            step_trace.tool_requests = tool_requests
            if self.config.provider == "anthropic":
                step_trace.stop_reason = stop_value
            else:
                step_trace.finish_reason = stop_value

            if assistant_text:
                last_text = assistant_text

            messages.append(self._assistant_message(response, assistant_text, tool_requests))

            if not tool_requests:
                trace.append(step_trace)
                self.on_step(step_trace)
                return LoopResult("completed", last_text, messages, trace, usage)

            if not self.config.allow_parallel_tool_calls:
                tool_requests = tool_requests[:1]
            tool_requests = tool_requests[: self.config.max_tool_calls_per_step]

            tool_results = [self._execute_tool(req) for req in tool_requests]
            step_trace.tool_results = tool_results
            messages.extend(self._tool_result_messages(tool_results))

            trace.append(step_trace)
            self.on_step(step_trace)

        return LoopResult(
            status="max_steps",
            text=last_text or f"[hit max_steps={self.config.max_steps} without final answer]",
            messages=messages,
            trace=trace,
            usage=usage,
        )

    def _call_model(self, messages: list[dict[str, Any]]) -> Any:
        for attempt in range(self.config.retry_api_errors + 1):
            try:
                if self.config.provider == "anthropic":
                    return self.client.messages.create(
                        model=self.config.model,
                        max_tokens=self.config.max_tokens,
                        temperature=self.config.temperature,
                        system=self.system_prompt,
                        tools=self.tool_schemas,
                        messages=messages,
                    )
                return self.client.chat.completions.create(
                    model=self.config.model,
                    messages=[{"role": "system", "content": self.system_prompt}] + messages,
                    tools=self.tool_schemas or None,
                    tool_choice="auto",
                    temperature=self.config.temperature,
                    max_tokens=self.config.max_tokens,
                    parallel_tool_calls=self.config.allow_parallel_tool_calls,
                )
            except (APIConnectionError, APIError{% if provider == "openai" %}, APITimeoutError{% endif %}) as exc:
                if attempt >= self.config.retry_api_errors:
                    raise
                time.sleep(min(2 ** attempt, 8))

    def _parse_response(self, response: Any) -> tuple[str, list[ToolRequest], str | None]:
        if self.config.provider == "anthropic":
            text_parts: list[str] = []
            tools: list[ToolRequest] = []
            for block in response.content:
                if block.type == "text":
                    text_parts.append(block.text)
                elif block.type == "tool_use":
                    tools.append(ToolRequest(block.id, block.name, dict(block.input), block))
            return "".join(text_parts), tools, response.stop_reason

        msg = response.choices[0].message
        tools = []
        for tc in msg.tool_calls or []:
            try:
                args = json.loads(tc.function.arguments or "{}")
            except json.JSONDecodeError:
                args = {"_error": "invalid_json", "_raw": tc.function.arguments}
            tools.append(ToolRequest(tc.id, tc.function.name, args, tc))
        return msg.content or "", tools, response.choices[0].finish_reason

    def _assistant_message(self, response: Any, text: str, tools: list[ToolRequest]) -> dict[str, Any]:
        if self.config.provider == "anthropic":
            return {"role": "assistant", "content": response.content}
        msg: dict[str, Any] = {"role": "assistant", "content": text or None}
        if tools:
            msg["tool_calls"] = [
                {
                    "id": t.id,
                    "type": "function",
                    "function": {"name": t.name, "arguments": json.dumps(t.arguments)},
                }
                for t in tools
            ]
        return msg

    def _execute_tool(self, request: ToolRequest) -> ToolResult:
        start = time.perf_counter()
        try:
            if request.arguments.get("_error") == "invalid_json":
                raise ValueError(f"invalid JSON arguments: {request.arguments.get('_raw')}")
            content = self.dispatch_tool(request.name, request.arguments)
            if not isinstance(content, str):
                content = json.dumps(content, ensure_ascii=False, default=str)
            return ToolResult(request.id, request.name, content, False, self._elapsed_ms(start))
        except Exception as exc:
            return ToolResult(request.id, request.name, f"[tool error] {exc}", True, self._elapsed_ms(start))

    def _tool_result_messages(self, results: list[ToolResult]) -> list[dict[str, Any]]:
        if self.config.provider == "anthropic":
            return [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": r.tool_call_id,
                            "content": r.content,
                            "is_error": r.is_error,
                        }
                        for r in results
                    ],
                }
            ]
        return [
            {
                "role": "tool",
                "tool_call_id": r.tool_call_id,
                "name": r.name,
                "content": r.content,
            }
            for r in results
        ]

    def trim_messages(self, messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Default trim keeps the most recent messages; override to preserve richer state."""
        limit = self.config.trim_history_after
        if len(messages) <= limit:
            return messages
        # Keep a blunt tail by default. Production templates should preserve
        # assistant tool_calls + tool/tool_result pairs when trimming.
        return messages[-limit:]

    def _accumulate_usage(self, response: Any, usage: dict[str, int]) -> None:
        try:
            if self.config.provider == "anthropic":
                usage["input_tokens"] += response.usage.input_tokens
                usage["output_tokens"] += response.usage.output_tokens
            else:
                usage["input_tokens"] += response.usage.prompt_tokens
                usage["output_tokens"] += response.usage.completion_tokens
        except Exception:
            return

    def api_fallback(self, exc: Exception) -> str:
        if isinstance(exc, AuthenticationError):
            return "[authentication failed]"
        return f"[LLM API error: {exc}]"

    @staticmethod
    def _elapsed_ms(start: float) -> int:
        return int((time.perf_counter() - start) * 1000)
```

