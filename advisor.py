#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
from urllib.request import Request, urlopen
import yaml

ROOT = Path(__file__).resolve().parent
MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")
API_URL = os.environ.get("DEEPSEEK_API_URL", "https://api.deepseek.com/chat/completions")

def read_need():
    return " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else (sys.stdin.read().strip() if not sys.stdin.isatty() else input().strip())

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

def deepseek_key():
    return os.environ.get("DEEPSEEK_API_KEY") or os.environ.get("DEEPSEEK_API") or os.environ["DeepSeekapi"]

def call_deepseek(prompt):
    payload = {
        "model": MODEL,
        "messages": [{"role": "system", "content": "Return only valid json."}, {"role": "user", "content": prompt}],
        "response_format": {"type": "json_object"},
        "temperature": 0.2,
        "max_tokens": 3000,
        "stream": False,
    }
    req = Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {deepseek_key()}"},
        method="POST",
    )
    with urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return json.loads(data["choices"][0]["message"]["content"])

def main():
    prompt = build_prompt(
        read_need(),
        load_architecture_patterns(),
        load_architecture_modifiers(),
        load_architecture_modules(),
        load_anti_patterns(),
    )
    print(json.dumps(call_deepseek(prompt), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
