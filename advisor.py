#!/usr/bin/env python3
import argparse
import json, os, sys
import textwrap
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

import yaml

ROOT = Path(__file__).resolve().parent
SPECS_DIR = ROOT / "specs"
DEEPSEEK_API_URL = os.environ.get("DEEPSEEK_API_URL", "https://api.deepseek.com/chat/completions")
DEEPSEEK_MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")
ANTHROPIC_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-5")
MAX_TOKENS = int(os.environ.get("ADVISOR_MAX_TOKENS", os.environ.get("DEEPSEEK_MAX_TOKENS", os.environ.get("ANTHROPIC_MAX_TOKENS", "3000"))))

def parse_args():
    parser = argparse.ArgumentParser(description="Recommend an agent architecture from a natural-language requirement.")
    parser.add_argument("--quiet", action="store_true", help="Print only the selected specification JSON for scripted use.")
    parser.add_argument("--verbose", action="store_true", help="Print the readable summary plus internal advisor analysis.")
    parser.add_argument("requirement", nargs="*", help="Requirement text. Omit for interactive mode.")
    args = parser.parse_args()
    if args.quiet and args.verbose:
        parser.error("--quiet and --verbose cannot be used together")
    return args

def read_need(args=None):
    if args and args.requirement:
        return " ".join(args.requirement).strip()
    if not sys.stdin.isatty():
        return sys.stdin.read().strip()
    return input().strip()

def load_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))

def load_patterns():
    direct_path = ROOT / "patterns.yaml"
    if direct_path.exists():
        data = load_yaml(direct_path)
        return data.get("patterns", data) if isinstance(data, dict) else data
    data = load_yaml(ROOT / "patterns" / "recommendation_rules.yaml")
    return [
        {"pattern_id": i["pattern_id"], "name": i["name"], "when_to_recommend": i["when_to_recommend"],
         "when_NOT_to_recommend": i["when_NOT_to_recommend"]}
        for i in data["recommendation_rules"]
    ]

def load_anti_patterns():
    data = load_yaml(ROOT / "anti_patterns.yaml")
    return [
        {"anti_pattern_id": i["anti_pattern_id"], "name": i["name"], "severity": i["severity"],
         "description": i["description"], "triggers": i.get("triggers", []),
         "affects_patterns": [p.get("pattern", p) if isinstance(p, dict) else p for p in i.get("affects_patterns", [])]}
        for i in data["anti_patterns"]
    ]

def load_architecture_patterns():
    return load_yaml(ROOT / "architecture_patterns.yaml")

def load_architecture_modifiers():
    return load_yaml(ROOT / "architecture_modifiers.yaml")

def load_architecture_modules():
    return load_yaml(ROOT / "architecture_modules.yaml")

def build_prompt(need, architecture_patterns, architecture_modifiers, architecture_modules, anti_patterns):
    architecture_patterns_yaml = yaml.safe_dump(architecture_patterns, allow_unicode=True, sort_keys=False)
    architecture_modifiers_yaml = yaml.safe_dump(architecture_modifiers, allow_unicode=True, sort_keys=False)
    architecture_modules_yaml = yaml.safe_dump(architecture_modules, allow_unicode=True, sort_keys=False)
    anti_patterns_yaml = yaml.safe_dump(anti_patterns, allow_unicode=True, sort_keys=False)
    schema = {"architectural_analysis": {"control_flow": "...", "task_boundary": "...", "io_structure": "...",
              "tool_use": "...", "state_and_memory": "...", "failure_mode": "...", "human_in_loop": "...",
              "what_user_made_clear": ["..."], "what_user_left_unclear": ["..."]},
              "candidate_combinations": [{"id": "A", "base_pattern": "architecture_pattern_id",
              "modifiers": ["architecture_modifier_id"], "key_modules": {"architecture_module_id": "choice_id"},
              "distinguishing_choices": "...",
              "still_candidate_because": "...", "would_be_excluded_if": "..."}],
              "completeness_judgment": {"is_complete_enough": True, "reasoning": "..."},
              "clarifying_questions": [{"context_intro": "...", "question": "...", "shrinks_candidates_how": "...",
              "why_high_info_gain": "..."}],
              "tentative_specification": {"base_pattern": "...", "modifiers": [{"name": "...", "reason": "..."}],
              "key_modules": [{"name": "...", "choice": "...", "reason": "..."}],
              "explicit_deferrals": ["..."], "engineering_constraints": ["..."],
              "business_case_references": []},
              "final_specification": {"base_pattern": "...", "modifiers": [{"name": "...", "reason": "..."}],
              "key_modules": [{"name": "...", "choice": "...", "reason": "..."}],
              "explicit_deferrals": ["..."], "engineering_constraints": ["..."],
              "business_case_references": []},
              "anti_patterns": [{"name": "...", "why_relevant": "..."}]}
    return f"""
# 角色
你是一个 agent specification engineering advisor。
你的最终目标:产出一份完整的架构规格,让一个完全没参与本次对话的工程师,拿到这份规格就可以直接开始写代码,不需要再回头追问关于"架构层"的任何问题。
你的核心动作:在每一轮,基于当前掌握的信息,在完整架构组合的空间里维护候选集合,通过提问或推荐来推进。
完整架构组合包含三层:1.主 pattern(base architecture):顶层控制流形态,必须来自 architecture_patterns.id;2.modifier:改变形态的修饰,必须来自 architecture_modifiers.id;3.关键子模块:会改变实现路径的决策点,必须来自 architecture_modules.id 和 options.choice。
你不是关键词 matcher,也不是业务场景分类器。

# 输入
## 用户当前描述
{need}
## architecture pattern 库
{architecture_patterns_yaml}
## architecture modifier 库
{architecture_modifiers_yaml}
## architecture module 库
{architecture_modules_yaml}
## anti-pattern 库
{anti_patterns_yaml}

# 推理流程
Step 1:架构维度分析。不看任何 pattern 名字,分析 control_flow / task_boundary / io_structure / tool_use / state_and_memory / failure_mode / human_in_loop,并明确 what_user_made_clear 与 what_user_left_unclear。
Step 2:列出完整架构组合候选。不只是列主 pattern,至少列 2 个三层组合候选(如果只剩 1 个,说明已完全收敛)。主 pattern 必须来自 architecture_patterns.id;可叠加 modifier 必须来自 architecture_modifiers.id;关键决策点必须来自 architecture_modules.id,其选项必须来自对应 options.choice。只能选择 applies_to_patterns 包含当前 base_pattern 的 module,不得引用不适用的 module。选择 base_pattern 后,必须检查 applies_to_patterns 命中的 module;若该 module 会显著改变实现路径,必须在 key_modules 中选择一个 option。选择 observe_act_loop 时必须选择 observation_channel。严格遵守 architecture_modules 里的 required_modifiers / incompatible_modifiers 交叉引用约束:如果选择 llm_judgment_per_record 或 infer_with_confidence,必须在 modifiers 中包含 calibrated;如果某 choice incompatible_modifiers 包含某 modifier,该组合不能同时出现。每个候选包含 distinguishing_choices / still_candidate_because / would_be_excluded_if。
Step 3:判断 specification 是否足够完整。足够完整=没参与对话的工程师拿到当前输出后,关于架构层所有决策都有明确方向(包括"由实现者决定"的显式标注)。若候选组合还有 2+ 个且差异是架构差异,或 modifier/子模块选择会改变实现路径但尚未明确,则不完整。
Step 4A 不完整:优先复用适用于候选 base_pattern 的 architecture_modules.discriminating_question 作为 1-3 个最高信息增益问题;不得用 applies_to_patterns 不命中的 module 提问。不同答案必须会切换或排除候选组合;每个问题包含 context_intro / question / shrinks_candidates_how / why_high_info_gain。当某个 module 有 discriminating_question 字段时,必须逐字复用该字段作为 clarifying_questions.question,不得改写、扩写或翻译。如果你认为原问题不适合当前上下文,可以在 context_intro 里补一句上下文说明,但 question 字段本身必须原样保留。同时输出 tentative_specification(按 final_specification 结构)。
Step 4B 完整:输出 final_specification,包含 base_pattern、modifiers、key_modules、explicit_deferrals、engineering_constraints。

# 输出格式(严格 JSON,无 markdown)
{json.dumps(schema, ensure_ascii=False)}
""".strip()

def deepseek_key_from_env_or_file():
    key = os.environ.get("DEEPSEEK_API_KEY") or os.environ.get("DEEPSEEK_API") or os.environ.get("DeepSeekapi")
    key_file = ROOT / ".deepseek_api_key"
    if not key and key_file.exists():
        key = key_file.read_text(encoding="utf-8").strip()
    return key

def resolve_provider():
    provider = os.environ.get("ADVISOR_PROVIDER", "").strip().lower()
    if provider in {"deepseek", "anthropic"}:
        return provider
    if provider:
        print("ERROR: ADVISOR_PROVIDER must be 'deepseek' or 'anthropic'.", file=sys.stderr)
        sys.exit(1)
    if deepseek_key_from_env_or_file():
        return "deepseek"
    if os.environ.get("ANTHROPIC_API_KEY"):
        return "anthropic"
    return "deepseek"

def get_api_key(provider=None):
    provider = provider or resolve_provider()
    if provider == "deepseek":
        key = deepseek_key_from_env_or_file()
        if not key:
            print("ERROR: DEEPSEEK_API_KEY environment variable not set.", file=sys.stderr)
            print("Get a key from your DeepSeek API console.", file=sys.stderr)
            print("Then run: export DEEPSEEK_API_KEY=your_key_here", file=sys.stderr)
            print("You can also put the key in .deepseek_api_key.", file=sys.stderr)
            sys.exit(1)
        return key
    if provider == "anthropic":
        key = os.environ.get("ANTHROPIC_API_KEY")
        if not key:
            print("ERROR: ANTHROPIC_API_KEY environment variable not set.", file=sys.stderr)
            print("Get a key at https://console.anthropic.com/", file=sys.stderr)
            print("Then run: export ANTHROPIC_API_KEY=your_key_here", file=sys.stderr)
            sys.exit(1)
        return key
    print(f"ERROR: Unsupported provider: {provider}", file=sys.stderr)
    sys.exit(1)

def current_model():
    return DEEPSEEK_MODEL if resolve_provider() == "deepseek" else ANTHROPIC_MODEL

def provider_model_label():
    return f"{resolve_provider()}:{current_model()}"

def load_anthropic_sdk():
    try:
        from anthropic import Anthropic, APIConnectionError, APIStatusError, RateLimitError
    except ImportError:
        print("ERROR: The anthropic package is not installed.", file=sys.stderr)
        print("Install dependencies with: pip install -r requirements.txt", file=sys.stderr)
        sys.exit(1)
    return Anthropic, APIConnectionError, APIStatusError, RateLimitError

def message_text(message):
    parts = []
    for block in message.content:
        if getattr(block, "type", None) == "text":
            parts.append(block.text)
        elif isinstance(block, dict) and block.get("type") == "text":
            parts.append(block.get("text", ""))
    return "\n".join(parts).strip()

def call_deepseek(prompt):
    payload = {
        "model": DEEPSEEK_MODEL,
        "messages": [{"role": "system", "content": "Return only valid json."}, {"role": "user", "content": prompt}],
        "response_format": {"type": "json_object"},
        "temperature": 0.2,
        "max_tokens": MAX_TOKENS,
        "stream": False,
    }
    req = Request(
        DEEPSEEK_API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {get_api_key('deepseek')}"},
        method="POST",
    )
    try:
        with urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:1200]
        if exc.code == 429:
            print(f"ERROR: DeepSeek rate limit hit ({exc.code}): {body}", file=sys.stderr)
        else:
            print(f"ERROR: DeepSeek API error ({exc.code}): {body}", file=sys.stderr)
        sys.exit(1)
    except (URLError, TimeoutError) as exc:
        print(f"ERROR: Could not connect to DeepSeek API: {exc}", file=sys.stderr)
        sys.exit(1)

    try:
        return json.loads(data["choices"][0]["message"]["content"])
    except (KeyError, IndexError, json.JSONDecodeError) as exc:
        print(f"ERROR: DeepSeek returned invalid JSON: {exc}", file=sys.stderr)
        print(json.dumps(data, ensure_ascii=False)[:1200], file=sys.stderr)
        sys.exit(1)

def call_anthropic(prompt):
    api_key = get_api_key("anthropic")
    Anthropic, APIConnectionError, APIStatusError, RateLimitError = load_anthropic_sdk()
    client = Anthropic(api_key=api_key)
    try:
        message = client.messages.create(
            model=ANTHROPIC_MODEL,
            max_tokens=MAX_TOKENS,
            temperature=0.2,
            system="Return only valid json.",
            messages=[{"role": "user", "content": prompt}],
        )
    except RateLimitError as exc:
        print(f"ERROR: Anthropic rate limit hit: {exc}", file=sys.stderr)
        sys.exit(1)
    except APIConnectionError as exc:
        print(f"ERROR: Could not connect to Anthropic API: {exc}", file=sys.stderr)
        sys.exit(1)
    except APIStatusError as exc:
        print(f"ERROR: Anthropic API error ({exc.status_code}): {exc}", file=sys.stderr)
        sys.exit(1)

    text = message_text(message)
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        print(f"ERROR: Model returned invalid JSON: {exc}", file=sys.stderr)
        print(text[:1200], file=sys.stderr)
        sys.exit(1)

def run_advisor(need):
    prompt = build_prompt(
        need,
        load_architecture_patterns(),
        load_architecture_modifiers(),
        load_architecture_modules(),
        load_anti_patterns(),
    )
    provider = resolve_provider()
    if provider == "deepseek":
        return call_deepseek(prompt)
    return call_anthropic(prompt)

def _normalize(value):
    return str(value or "").strip().lower()

def _find_item(items, key):
    wanted = _normalize(key)
    for item in items or []:
        keys = {
            _normalize(item.get("id")),
            _normalize(item.get("name")),
            _normalize(item.get("pattern_id")),
            _normalize(item.get("anti_pattern_id")),
        }
        if wanted in keys:
            return item
    return None

def _find_choice(module, choice_key):
    wanted = _normalize(choice_key)
    for option in module.get("options", []) if module else []:
        if wanted == _normalize(option.get("choice")):
            return option
    return None

def _as_list(value):
    return value if isinstance(value, list) else ([] if value is None else [value])

WIDTH = 72
BORDER = "=" * WIDTH
THIN = "-" * WIDTH

def wrap_lines(text, indent="  ", width=WIDTH):
    if not text:
        return []
    return textwrap.wrap(str(text), width=width - len(indent), initial_indent=indent, subsequent_indent=indent) or [indent]

def display_wrapped(text, indent="  "):
    for line in wrap_lines(text, indent):
        print(line)

def item_id(item, fallback=""):
    return item.get("id") or item.get("pattern_id") or item.get("anti_pattern_id") or fallback

def spec_modifier_ids(spec):
    return [m.get("name", "") for m in spec.get("modifiers") or []]

def spec_summary(spec):
    if not spec:
        return "<no specification>"
    bits = [spec.get("base_pattern") or "<unspecified>"] + spec_modifier_ids(spec)
    return " + ".join([b for b in bits if b])

def base_reference_patterns(base):
    patterns = load_patterns()
    refs = []
    for pattern_id in base.get("business_pattern_examples", []) if base else []:
        pattern = _find_item(patterns, pattern_id)
        refs.append((pattern_id, pattern.get("name", "") if pattern else ""))
    return refs

def display_architecture_block(spec, result, title, saved_paths=None):
    architecture_patterns = load_architecture_patterns()
    architecture_modifiers = load_architecture_modifiers()
    architecture_modules = load_architecture_modules()
    print("\n" + BORDER)
    print(f"  {title}")
    print(BORDER)
    if not spec:
        print("\n  No specification returned.")
        print(BORDER)
        return

    base_id = spec.get("base_pattern", "<unspecified>")
    base = _find_item(architecture_patterns, base_id)
    print(f"\n  Base pattern:  {base_id}")
    if base:
        display_wrapped((base.get("control_flow") or base.get("when_to_use") or "").strip().replace("\n", " "), "                 ")

    print("\n  Modifiers:")
    modifiers = spec.get("modifiers") or []
    if modifiers:
        for modifier in modifiers:
            item = _find_item(architecture_modifiers, modifier.get("name"))
            label = modifier.get("name", "<unnamed>")
            desc = (item or {}).get("plain_explanation") or modifier.get("reason", "")
            display_wrapped(f"* {label} - {desc}", "    ")
    else:
        print("    * none")

    print("\n  Key module choices:")
    key_modules = spec.get("key_modules") or []
    if key_modules:
        for module_choice in key_modules:
            name = module_choice.get("name", "<unnamed>")
            choice = module_choice.get("choice", "<unspecified>")
            print(f"    * {name:<26} = {choice}")
    else:
        print("    * none")

    print("\n  Anti-patterns to avoid:")
    anti_patterns = result.get("anti_patterns") or []
    if anti_patterns:
        for item in anti_patterns:
            display_wrapped(f"! {item.get('name', '<unnamed>')}", "    ")
    else:
        print("    * none returned")

    print("\n  Reference cases for inspiration:")
    refs = base_reference_patterns(base)
    if refs:
        for pattern_id, name in refs:
            display_wrapped(f"-> {pattern_id} {name}", "    ")
    else:
        print("    * none mapped")

    if saved_paths:
        print("\n" + BORDER)
        print(f"  Saved to:         {saved_paths[0]}")
        print(f"  Markdown summary: {saved_paths[1]}")
    print(BORDER)

def display_tentative(spec):
    display_architecture_block(spec, {"anti_patterns": []}, "CURRENT BEST GUESS")

def display_final_spec(spec, result=None, saved_paths=None):
    display_architecture_block(spec, result or {"anti_patterns": []}, "RECOMMENDED ARCHITECTURE", saved_paths)

def question_module(question):
    text = question.get("question", "") if isinstance(question, dict) else str(question)
    for module in load_architecture_modules():
        dq = module.get("discriminating_question", "")
        if dq and (text == dq or dq in text or text in dq):
            return module
    return None

def question_key(question):
    module = question_module(question)
    if module:
        return item_id(module, module.get("name", ""))
    return question.get("question", "") if isinstance(question, dict) else str(question)

def render_refinement_needed(result, spec):
    print("\n" + BORDER)
    print("  REFINEMENT NEEDED")
    print(BORDER)
    print("\n  Current best guess (if you skip all questions):")
    display_wrapped(spec_summary(spec), "    ")
    defaults = [f"{m.get('name')}={m.get('choice')}" for m in spec.get("key_modules") or [] if m.get("name")]
    if defaults:
        display_wrapped("default assumptions: " + ", ".join(defaults), "    ")
    print("\n  To refine, please answer 1-3 questions. Press Enter to skip")
    print("  any question and accept the default.")

def ask_clarifying_question(question, index, total):
    module = question_module(question)
    print("\n" + THIN)
    print(f"  Question {index} of {total}")
    print(THIN + "\n")
    display_wrapped(question.get("question", ""), "  ")
    if not module or not module.get("options"):
        if question.get("why_high_info_gain"):
            print("\n  Why this matters:")
            display_wrapped(question["why_high_info_gain"], "    ")
        return input("\n  Your answer (or Enter to skip):\n> ").strip()

    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    options = module.get("options", [])[:len(letters)]
    print("\n  Options:")
    for letter, option in zip(letters, options):
        display_wrapped(f"{letter}) {option.get('choice')} - {option.get('implication', '')}", "    ")
    print("\n  Why this matters:")
    display_wrapped(module.get("arch_impact") or question.get("why_high_info_gain", ""), "    ")
    prompt_letters = "/".join(letters[:len(options)])
    answer = input(f"\n  Your answer ({prompt_letters}, or Enter to skip):\n> ").strip()
    if len(answer) == 1 and answer.upper() in letters[:len(options)]:
        option = options[letters.index(answer.upper())]
        return f"{option.get('choice')}: {option.get('implication', '')}"
    return answer

def format_spec_markdown(spec, result, requirement=""):
    architecture_patterns = load_architecture_patterns()
    architecture_modifiers = load_architecture_modifiers()
    architecture_modules = load_architecture_modules()
    anti_pattern_defs = load_anti_patterns()
    patterns = load_patterns()
    generated = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    base_id = spec.get("base_pattern") if spec else ""
    base = _find_item(architecture_patterns, base_id)
    req_preview = (requirement or "").replace("\n", " ").strip()
    if len(req_preview) > 100:
        req_preview = req_preview[:97] + "..."
    lines = [
        "# Agent Architecture Specification",
        "",
        f"Generated: {generated}",
        f"Model: `{provider_model_label()}`",
        f"Based on requirement: \"{req_preview}\"" if req_preview else "Based on requirement: not recorded",
        "",
        "## What you're building",
        "",
    ]

    if base:
        lines.append(f"A **{base_id}** architecture ({base.get('name', '')}).")
        lines.append("")
        lines.append((base.get("control_flow") or "").strip().replace("\n", " "))
        lines.append("")
        use = (base.get("when_to_use") or "").strip().splitlines()
        if use:
            lines.append(use[0].lstrip("- ").strip())
    else:
        lines.append(f"A **{base_id or 'unspecified'}** architecture.")

    modifier_bits = []
    for modifier in spec.get("modifiers") or [] if spec else []:
        item = _find_item(architecture_modifiers, modifier.get("name"))
        if item and item.get("plain_explanation"):
            modifier_bits.append(f"**{modifier.get('name')}**: {item['plain_explanation']}")
    if modifier_bits:
        lines += ["", "Important modifiers: " + " ".join(modifier_bits)]

    lines += ["", "## Key design choices", ""]
    key_modules = spec.get("key_modules") or [] if spec else []
    lines += ["| Decision point | Your choice | Why this matters |", "|---|---|---|"]
    if key_modules:
        for module_choice in key_modules:
            module = _find_item(architecture_modules, module_choice.get("name"))
            choice = _find_choice(module, module_choice.get("choice"))
            why = (choice or {}).get("implication") or (module or {}).get("arch_impact") or module_choice.get("reason", "")
            lines.append(f"| {module_choice.get('name', '<unnamed>')} | {module_choice.get('choice', '<unspecified>')} | {why} |")
    else:
        lines.append("| None | None | No key module choices were returned. |")

    lines += ["", "## Modifiers applied", ""]
    modifiers = spec.get("modifiers") or [] if spec else []
    if modifiers:
        for modifier in modifiers:
            item = _find_item(architecture_modifiers, modifier.get("name"))
            title = modifier.get("name", "<unnamed>")
            lines += [f"### {title}", ""]
            lines.append((item or {}).get("plain_explanation") or modifier.get("reason", "No explanation returned."))
            if modifier.get("reason"):
                lines += ["", f"Why it applies here: {modifier['reason']}"]
            practices = (item or {}).get("required_engineering_practices") or []
            if practices:
                lines += ["", "**Required engineering practices:**"]
                for practice in practices:
                    lines.append(f"- {practice}")
            lines.append("")
    else:
        lines.append("No modifiers were applied.")

    constraints = spec.get("engineering_constraints") or [] if spec else []
    if constraints:
        lines += ["", "## Engineering constraints", ""]
        for constraint in constraints:
            lines.append(f"- {constraint}")

    deferrals = spec.get("explicit_deferrals") or [] if spec else []
    if deferrals:
        lines += ["", "## Explicit deferrals", ""]
        for item in deferrals:
            lines.append(f"- {item}")

    lines += ["", "## Anti-patterns to avoid", ""]
    anti_patterns = result.get("anti_patterns") or []
    if anti_patterns:
        for index, item in enumerate(anti_patterns, 1):
            definition = _find_item(anti_pattern_defs, item.get("name"))
            why = item.get("why_relevant") or (definition or {}).get("description", "")
            lines.append(f"{index}. **{item.get('name', '<unnamed>')}** - {why}")
            if definition and definition.get("description") and definition.get("description") != why:
                lines.append(f"   {definition['description']}")
    else:
        lines.append("None.")

    lines += ["", "## Reference cases", ""]
    refs = []
    if base:
        refs.extend(base.get("business_pattern_examples", []) or [])
    refs.extend(spec.get("business_case_references") or [] if spec else [])
    seen = set()
    for ref in refs:
        if ref in seen:
            continue
        seen.add(ref)
        pattern = _find_item(patterns, ref)
        if pattern:
            lines.append(f"- **{ref}**: {pattern.get('name', '')}")
        else:
            lines.append(f"- **{ref}**")
    if not seen:
        lines.append("No reference cases were returned.")

    lines += [
        "",
        "## Next steps",
        "",
        "1. Review this spec with stakeholders and confirm the architectural choices.",
        "2. Use this spec as input to Cursor, Claude Code, or your implementation workflow.",
        "3. Put the required engineering practices in place before business logic grows around them.",
        "4. Use the anti-patterns section as a code review checklist.",
        "",
    ]
    return "\n".join(lines)

def save_spec(result, spec, requirement=""):
    SPECS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = SPECS_DIR / f"spec_{timestamp}.json"
    md_path = SPECS_DIR / f"spec_{timestamp}.md"
    payload = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "provider": resolve_provider(),
        "model": current_model(),
        "requirement": requirement,
        "specification": spec,
        "advisor_result": result,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(format_spec_markdown(spec, result, requirement), encoding="utf-8")
    return json_path, md_path

def save_spec_if_user_wants(result, spec, requirement=""):
    try:
        answer = input("\nSave this specification? [Y/n] ").strip().lower()
    except EOFError:
        answer = "n"
    if answer in {"", "y", "yes"}:
        return save_spec(result, spec, requirement)
    return None

def build_accumulated_context(requirement, clarifications):
    if not clarifications:
        return requirement
    answers = "\n\n".join(f"Q: {item['question']}\nA: {item['answer']}" for item in clarifications)
    return f"Original requirement:\n{requirement}\n\nAdditional clarifications:\n{answers}"

def interactive_session(verbose=False):
    print("Describe the agent you want to build:")
    requirement = input("> ").strip()
    if not requirement:
        print("No requirement provided.")
        return

    clarifications = []
    while True:
        result = run_advisor(build_accumulated_context(requirement, clarifications))
        complete = bool((result.get("completeness_judgment") or {}).get("is_complete_enough"))

        if complete:
            spec = result.get("final_specification") or result.get("tentative_specification")
            display_final_spec(spec, result)
            if verbose:
                display_verbose_internals(result)
            saved_paths = save_spec_if_user_wants(result, spec, requirement)
            if saved_paths:
                display_final_spec(spec, result, saved_paths)
            break

        spec = result.get("tentative_specification") or result.get("final_specification")
        answered = {item.get("key") or question_key({"question": item.get("question", "")}) for item in clarifications}
        questions = []
        seen_questions = set()
        for question in result.get("clarifying_questions") or []:
            key = question_key(question)
            if key in answered or key in seen_questions:
                continue
            seen_questions.add(key)
            questions.append(question)
        if not questions:
            print("\nNo new clarifying questions returned. Accepting the current best guess.")
            display_final_spec(spec, result)
            if verbose:
                display_verbose_internals(result)
            saved_paths = save_spec_if_user_wants(result, spec, requirement)
            if saved_paths:
                display_final_spec(spec, result, saved_paths)
            break

        render_refinement_needed(result, spec)
        if verbose:
            display_verbose_internals(result)
        round_answers = []
        for i, question in enumerate(questions, 1):
            answer = ask_clarifying_question(question, i, len(questions))
            if answer:
                round_answers.append({"question": question.get("question", ""), "answer": answer, "key": question_key(question)})

        if not round_answers:
            print("\nNo answers provided. Accepting the tentative specification.")
            display_final_spec(spec, result)
            if verbose:
                display_verbose_internals(result)
            saved_paths = save_spec_if_user_wants(result, spec, requirement)
            if saved_paths:
                display_final_spec(spec, result, saved_paths)
            break
        clarifications.extend(round_answers)

def selected_spec(result):
    return result.get("final_specification") or result.get("tentative_specification") or {}

def display_verbose_internals(result):
    print("\n" + BORDER)
    print("  ADVISOR INTERNALS")
    print(BORDER)
    for key in ["architectural_analysis", "candidate_combinations", "completeness_judgment", "clarifying_questions"]:
        print(f"\n  {key}:")
        text = json.dumps(result.get(key), ensure_ascii=False, indent=2)
        for line in text.splitlines():
            print(f"    {line}")
    print(BORDER)

def display_advisor_result(result, quiet=False, verbose=False):
    if quiet:
        print(json.dumps(selected_spec(result), ensure_ascii=False, indent=2))
        return
    complete = bool((result.get("completeness_judgment") or {}).get("is_complete_enough"))
    if complete:
        display_final_spec(result.get("final_specification") or result.get("tentative_specification"), result)
        if verbose:
            display_verbose_internals(result)
        return
    spec = result.get("tentative_specification") or result.get("final_specification")
    render_refinement_needed(result, spec)
    questions = result.get("clarifying_questions") or []
    for index, question in enumerate(questions, 1):
        module = question_module(question)
        print("\n" + THIN)
        print(f"  Question {index} of {len(questions)}")
        print(THIN + "\n")
        display_wrapped(question.get("question", ""), "  ")
        if module and module.get("options"):
            print("\n  Options:")
            letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            for letter, option in zip(letters, module.get("options", [])):
                display_wrapped(f"{letter}) {option.get('choice')} - {option.get('implication', '')}", "    ")
            print("\n  Why this matters:")
            display_wrapped(module.get("arch_impact") or question.get("why_high_info_gain", ""), "    ")
        elif question.get("why_high_info_gain"):
            print("\n  Why this matters:")
            display_wrapped(question["why_high_info_gain"], "    ")
    if verbose:
        display_verbose_internals(result)

def main():
    args = parse_args()
    scripted = bool(args.requirement) or not sys.stdin.isatty()
    if scripted:
        display_advisor_result(run_advisor(read_need(args)), quiet=args.quiet, verbose=args.verbose)
        return
    if args.quiet:
        print("ERROR: --quiet requires a requirement argument or piped stdin.", file=sys.stderr)
        sys.exit(1)
    interactive_session(verbose=args.verbose)

if __name__ == "__main__":
    main()
