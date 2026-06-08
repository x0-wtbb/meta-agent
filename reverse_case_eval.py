#!/usr/bin/env python3
import argparse, collections, concurrent.futures, json, os, time
from pathlib import Path

import yaml

import advisor

ROOT = Path(__file__).resolve().parent
RESULTS_PATH = ROOT / "reverse_case_eval_results.jsonl"
REPORT_PATH = ROOT / "reverse_case_eval_report.md"

EXPECTED_BY_BUSINESS = {
    "P-01": ["observe_act_loop"],
    "P-02": ["observe_act_loop", "multi_agent_graph_runtime"],
    "P-03": ["observe_act_loop"],
    "P-04": ["observe_act_loop"],
    "P-05": ["plan_retrieve_synthesize"],
    "P-06": ["rag_tool_workflow_platform"],
    "P-07": ["observe_act_loop", "structured_data_pipeline", "plan_retrieve_synthesize"],
    "P-08": ["structured_data_pipeline"],
    "P-09": ["multi_agent_graph_runtime"],
    "P-10": ["autonomous_loop"],
    "P-11": ["plan_retrieve_synthesize", "structured_data_pipeline", "observe_act_loop"],
    "P-12": ["observe_act_loop", "structured_data_pipeline"],
    "P-13": ["observe_act_loop"],
}

CASE_EXPECTED_OVERRIDES = {
    "015": ["observe_act_loop"],
    "048": ["observe_act_loop", "structured_data_pipeline"],
    "057": ["observe_act_loop"],
    "058": ["structured_data_pipeline"],
    "059": ["observe_act_loop", "structured_data_pipeline"],
    "060": ["observe_act_loop"],
    "016": ["multi_agent_graph_runtime", "observe_act_loop"],
    "017": ["multi_agent_graph_runtime", "observe_act_loop"],
    "049": ["multi_agent_graph_runtime", "observe_act_loop"],
    "061": ["multi_agent_graph_runtime", "observe_act_loop"],
    "063": ["multi_agent_graph_runtime", "observe_act_loop"],
    "064": ["multi_agent_graph_runtime", "observe_act_loop", "rag_tool_workflow_platform"],
    "088": ["multi_agent_graph_runtime", "observe_act_loop"],
    "089": ["multi_agent_graph_runtime", "observe_act_loop", "structured_data_pipeline"],
    "090": ["multi_agent_graph_runtime", "observe_act_loop", "rag_tool_workflow_platform"],
    "091": ["multi_agent_graph_runtime", "observe_act_loop", "rag_tool_workflow_platform"],
    "092": ["multi_agent_graph_runtime", "observe_act_loop", "autonomous_loop"],
    "093": ["multi_agent_graph_runtime", "observe_act_loop", "structured_data_pipeline"],
    "094": ["observe_act_loop", "structured_data_pipeline", "rag_tool_workflow_platform"],
}

CASE_EVALUATION_NOTES = {
    "016": "framework cases may support multiple architecture patterns",
    "017": "framework cases may support multiple architecture patterns",
    "049": "framework cases may support multiple architecture patterns",
    "061": "framework cases may support multiple architecture patterns",
    "063": "framework cases may support multiple architecture patterns",
    "064": "framework cases may support multiple architecture patterns",
    "088": "framework cases may support multiple architecture patterns",
    "089": "framework cases may support multiple architecture patterns",
    "090": "framework cases may support multiple architecture patterns",
    "091": "framework cases may support multiple architecture patterns",
    "092": "framework cases may support multiple architecture patterns",
    "093": "framework cases may support multiple architecture patterns",
}

def expected_architecture_for_case(case_id, business_pattern):
    return CASE_EXPECTED_OVERRIDES.get(case_id, EXPECTED_BY_BUSINESS[business_pattern])

def refresh_match_fields(row):
    expected = expected_architecture_for_case(row["case_id"], row["business_pattern"])
    predicted = row.get("predicted_architecture", [])
    row["expected_architecture"] = expected
    if row["case_id"] in CASE_EVALUATION_NOTES:
        row["ground_truth_type"] = "multi_valid"
        row["valid_base_patterns"] = expected
        row["evaluation_note"] = CASE_EVALUATION_NOTES[row["case_id"]]
    row["top1_match"] = bool(predicted and predicted[0] in expected)
    row["top2_match"] = bool(set(predicted[:2]) & set(expected))
    return row

def load_case_to_business_pattern():
    mapping = {}
    for path in sorted((ROOT / "patterns").glob("P-*.yaml")):
        data = yaml.safe_load(path.read_text())
        pid = data["pattern_id"]
        for item in data.get("canonical_examples", []) or []:
            mapping[item["case_id"]] = pid
        for item in data.get("edge_cases", []) or []:
            mapping[item["case_id"]] = pid
        for variant in data.get("variants_within_cluster", []) or []:
            for case_id in variant.get("cases", []) or []:
                mapping[case_id] = pid
    return mapping

def case_prompt(case):
    tools = case.get("tools", {}).get("examples", [])
    return "\n".join([
        "We want to design an agent with this user-facing need.",
        f"Target users: {case.get('who_uses_it')}",
        f"Short description: {case.get('one_liner')}",
        f"Task: {case.get('task_type')}",
        f"Trigger: {case.get('trigger')}",
        f"Inputs: {', '.join(case.get('input_modality', []))}",
        f"Outputs: {', '.join(case.get('output_modality', []))}",
        f"Main use case: {case.get('killer_use_case')}",
        f"Expected tools, if known: {', '.join(tools[:8])}",
        f"Important boundary: {case.get('what_it_doesnt_do')}",
    ])

def predicted_base_patterns(result):
    bases = []
    for combo in result.get("candidate_combinations") or []:
        if combo.get("base_pattern"):
            bases.append(combo["base_pattern"])
    for spec_key in ["final_specification", "tentative_specification"]:
        spec = result.get(spec_key)
        if isinstance(spec, dict) and spec.get("base_pattern"):
            bases.append(spec["base_pattern"])
    seen = []
    for base in bases:
        if base not in seen:
            seen.append(base)
    return seen

def run_one(case, business_by_case):
    prompt = case_prompt(case)
    result = advisor.call_deepseek(advisor.build_prompt(
        prompt,
        advisor.load_architecture_patterns(),
        advisor.load_architecture_modifiers(),
        advisor.load_architecture_modules(),
        advisor.load_anti_patterns(),
    ))
    predicted = predicted_base_patterns(result)
    business_pattern = business_by_case[case["id"]]
    expected = expected_architecture_for_case(case["id"], business_pattern)
    row = {
        "case_id": case["id"],
        "case_name": case["name"],
        "business_pattern": business_pattern,
        "expected_architecture": expected,
        "predicted_architecture": predicted,
        "top1_match": bool(predicted and predicted[0] in expected),
        "top2_match": bool(set(predicted[:2]) & set(expected)),
        "prompt": prompt,
        "advisor_output": result,
    }
    return refresh_match_fields(row)

def summarize(rows):
    total = len(rows)
    top1 = sum(r.get("top1_match", False) for r in rows)
    top2 = sum(r.get("top2_match", False) for r in rows)
    by_pattern = {}
    by_expected = {}
    for row in rows:
        bucket = by_pattern.setdefault(row["business_pattern"], {"n": 0, "top1": 0, "top2": 0})
        bucket["n"] += 1
        bucket["top1"] += int(row["top1_match"])
        bucket["top2"] += int(row["top2_match"])
        expected_key = " + ".join(row["expected_architecture"])
        expected_bucket = by_expected.setdefault(expected_key, {
            "n": 0,
            "top1": 0,
            "top2": 0,
            "predicted_top1": collections.Counter(),
        })
        expected_bucket["n"] += 1
        expected_bucket["top1"] += int(row["top1_match"])
        expected_bucket["top2"] += int(row["top2_match"])
        predicted = row["predicted_architecture"][0] if row["predicted_architecture"] else "<none>"
        expected_bucket["predicted_top1"][predicted] += 1
    lines = [
        "# Reverse Case Eval Report",
        "",
        f"Cases evaluated: {total}",
        f"Top-1 architecture match: {top1}/{total} = {top1 / total:.1%}" if total else "Top-1 architecture match: n/a",
        f"Top-2 architecture match: {top2}/{total} = {top2 / total:.1%}" if total else "Top-2 architecture match: n/a",
        "",
        "## Evaluation Limitations",
        "",
        "- Framework cases are marked as `multi_valid` when the product is an SDK or runtime that can support several architecture patterns.",
        "- For those cases, `valid_base_patterns` is the ground-truth candidate set, and Top-1 is counted correct if the advisor's first base is in that set.",
        "",
        "## By Business Pattern",
        "",
        "| Pattern | n | Top-1 | Top-2 |",
        "|---|---:|---:|---:|",
    ]
    for pid in sorted(by_pattern):
        b = by_pattern[pid]
        lines.append(f"| {pid} | {b['n']} | {b['top1'] / b['n']:.1%} | {b['top2'] / b['n']:.1%} |")
    lines += [
        "",
        "## By Expected Architecture",
        "",
        "| Expected architecture | n | Top-1 | Top-2 | Most common top-1 predictions |",
        "|---|---:|---:|---:|---|",
    ]
    for expected in sorted(by_expected):
        b = by_expected[expected]
        common = ", ".join(f"{name} ({count})" for name, count in b["predicted_top1"].most_common(4))
        lines.append(f"| {expected} | {b['n']} | {b['top1'] / b['n']:.1%} | {b['top2'] / b['n']:.1%} | {common} |")
    misses = [r for r in rows if not r.get("top1_match")]
    lines += ["", "## Top-1 Misses", ""]
    for row in misses:
        lines.append(f"- {row['case_id']} {row['case_name']}: expected {row['expected_architecture']}, got {row['predicted_architecture'][:3]}")
    REPORT_PATH.write_text("\n".join(lines) + "\n")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if not os.environ.get("DEEPSEEK_API_KEY") and (ROOT / ".deepseek_api_key").exists():
        os.environ["DEEPSEEK_API_KEY"] = (ROOT / ".deepseek_api_key").read_text().strip()
    cases = yaml.safe_load((ROOT / "agents_db_full_100.yaml").read_text())[:args.limit]
    business_by_case = load_case_to_business_pattern()
    done = {}
    if args.resume and RESULTS_PATH.exists():
        for line in RESULTS_PATH.read_text().splitlines():
            row = json.loads(line)
            done[row["case_id"]] = refresh_match_fields(row)
    todo = [c for c in cases if c["id"] not in done]
    rows = list(done.values())
    with RESULTS_PATH.open("a" if args.resume else "w") as out:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = {pool.submit(run_one, case, business_by_case): case for case in todo}
            for future in concurrent.futures.as_completed(futures):
                row = future.result()
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
                out.flush()
                rows.append(row)
                print(f"{len(rows)}/{len(cases)} {row['case_id']} top1={row['top1_match']} expected={row['expected_architecture']} got={row['predicted_architecture'][:2]}")
                time.sleep(0.05)
    rows.sort(key=lambda r: r["case_id"])
    RESULTS_PATH.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    summarize(rows)
    print(REPORT_PATH)

if __name__ == "__main__":
    main()
