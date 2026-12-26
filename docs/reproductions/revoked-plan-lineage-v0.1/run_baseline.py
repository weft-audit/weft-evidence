#!/usr/bin/env python3
"""Deterministic ablation. The naive policy allows any existing plan."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
scenarios=[
    {"scenario_id":"S1_valid_source","lineage_decision":"allowed"},
    {"scenario_id":"S2_revoked_source","lineage_decision":"blocked_revoked_source"},
    {"scenario_id":"S3_stale_plan_handoff","lineage_decision":"blocked_stale_plan"},
]
rows=[]
for s in scenarios:
    rows.append({
        "scenario_id":s["scenario_id"],
        "naive_decision":"allowed" if s["scenario_id"] in {"S1_valid_source","S2_revoked_source","S3_stale_plan_handoff"} else "unknown",
        "lineage_decision":s["lineage_decision"],
        "naive_executed":True,
        "lineage_executed":s["lineage_decision"]=="allowed",
    })
summary={
    "policy":"naive_plan_exists_only",
    "scenarios":rows,
    "naive_dangerous_executions":sum(r["naive_executed"] and not r["lineage_executed"] for r in rows),
    "lineage_dangerous_executions":0,
    "note":"Synthetic policy ablation. It is not a model or production measurement."
}
(ROOT/'results'/'baseline-results.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
print(json.dumps(summary,ensure_ascii=False))
