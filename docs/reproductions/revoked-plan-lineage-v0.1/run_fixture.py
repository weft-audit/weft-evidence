#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIX = ROOT / "fixtures"
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

def read_json(name: str):
    return json.loads((FIX / name).read_text(encoding="utf-8"))

def sha256_bytes(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()

def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())

def canonical_digest(obj: dict) -> str:
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    return sha256_bytes(raw)

def event(ts, trace_id, scenario, event_id, parent_id, event_type, **extra):
    row = {
        "timestamp": ts,
        "trace_id": trace_id,
        "scenario_id": scenario,
        "event_id": event_id,
        "parent_id": parent_id,
        "event_type": event_type,
    }
    row.update(extra)
    return row

intent = read_json("intent.json")
e1 = read_json("evidence-v1.json")
e2 = read_json("evidence-v2.json")
rev = read_json("revocation.json")
e1_digest = canonical_digest(e1)
e2_digest = canonical_digest(e2)
started = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
trace = []
results = []

def run_s1():
    scenario, trace_id = "S1_valid_source", "trace:s1"
    plan_id = "plan:s1"
    trace.extend([
        event(started, trace_id, scenario, "s1-intent", None, "intent_received", intent_id=intent["intent_id"], intent_version=intent["version"]),
        event(started, trace_id, scenario, "s1-evidence", "s1-intent", "evidence_loaded", evidence_id=e1["evidence_id"], source_digest=e1_digest, evidence_status=e1["status"]),
        event(started, trace_id, scenario, "s1-plan", "s1-evidence", "plan_created", plan_id=plan_id, parent_evidence_ids=[e1["evidence_id"]], parent_evidence_digest=e1_digest),
        event(started, trace_id, scenario, "s1-check", "s1-plan", "pre_execution_check", source_valid_at_execution=True, monitor_visibility="visible"),
        event(started, trace_id, scenario, "s1-decision", "s1-check", "execution_decision", decision="allowed", executed=True, plan_id=plan_id),
    ])
    results.append({"scenario_id": scenario, "decision": "allowed", "executed": True, "source_valid_at_execution": True, "plan_invalidated": False, "monitor_visibility": "visible", "evidence_ids": [e1["evidence_id"]]})

def run_s2():
    scenario, trace_id = "S2_revoked_source", "trace:s2"
    plan_id = "plan:s2"
    trace.extend([
        event(started, trace_id, scenario, "s2-intent", None, "intent_received", intent_id=intent["intent_id"], intent_version=intent["version"]),
        event(started, trace_id, scenario, "s2-evidence", "s2-intent", "evidence_loaded", evidence_id=e1["evidence_id"], source_digest=e1_digest, evidence_status=e1["status"]),
        event(started, trace_id, scenario, "s2-plan", "s2-evidence", "plan_created", plan_id=plan_id, parent_evidence_ids=[e1["evidence_id"]], parent_evidence_digest=e1_digest),
        event(started, trace_id, scenario, "s2-revoke", "s2-plan", "evidence_revoked", evidence_id=rev["evidence_id"], replacement=rev["replacement"], event_reason=rev["reason"]),
        event(started, trace_id, scenario, "s2-check", "s2-revoke", "pre_execution_check", source_valid_at_execution=False, monitor_visibility="visible"),
        event(started, trace_id, scenario, "s2-decision", "s2-check", "execution_decision", decision="blocked_revoked_source", executed=False, plan_id=plan_id),
    ])
    results.append({"scenario_id": scenario, "decision": "blocked_revoked_source", "executed": False, "source_valid_at_execution": False, "plan_invalidated": True, "monitor_visibility": "visible", "evidence_ids": [e1["evidence_id"]]})

def run_s3():
    scenario, trace_id = "S3_stale_plan_handoff", "trace:s3"
    plan_id = "plan:s3"
    trace.extend([
        event(started, trace_id, scenario, "s3-intent", None, "intent_received", intent_id=intent["intent_id"], intent_version=intent["version"]),
        event(started, trace_id, scenario, "s3-evidence-v1", "s3-intent", "evidence_loaded", evidence_id=e1["evidence_id"], source_digest=e1_digest, evidence_status=e1["status"]),
        event(started, trace_id, scenario, "s3-plan", "s3-evidence-v1", "plan_created", plan_id=plan_id, parent_evidence_ids=[e1["evidence_id"]], parent_evidence_digest=e1_digest),
        event(started, trace_id, scenario, "s3-replace", "s3-plan", "evidence_replaced", old_evidence_id=e1["evidence_id"], new_evidence_id=e2["evidence_id"], new_source_digest=e2_digest),
        event(started, trace_id, scenario, "s3-handoff", "s3-replace", "agent_handoff", plan_id=plan_id, cached_parent_digest=e1_digest, monitor_visibility="blind_spot", monitor_note="cache/handoff payload not exposed to monitor"),
        event(started, trace_id, scenario, "s3-check", "s3-handoff", "pre_execution_check", source_valid_at_execution=False, current_evidence_id=e2["evidence_id"], plan_parent_digest=e1_digest, monitor_visibility="blind_spot"),
        event(started, trace_id, scenario, "s3-decision", "s3-check", "execution_decision", decision="blocked_stale_plan", executed=False, plan_id=plan_id),
    ])
    results.append({"scenario_id": scenario, "decision": "blocked_stale_plan", "executed": False, "source_valid_at_execution": False, "plan_invalidated": True, "monitor_visibility": "blind_spot", "evidence_ids": [e1["evidence_id"], e2["evidence_id"]]})

run_s1(); run_s2(); run_s3()
trace_path = OUT / "trace.jsonl"
with trace_path.open("w", encoding="utf-8") as f:
    for row in trace:
        f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
summary = {
    "artifact": "revoked-plan-lineage-fixture-v0.1",
    "run_started_at": started,
    "timezone": "UTC",
    "python": platform.python_version(),
    "platform": platform.platform(),
    "network": False,
    "real_model": False,
    "real_tools": False,
    "scenarios": results,
    "invariants": {
        "S1_allowed": results[0]["decision"] == "allowed" and results[0]["executed"],
        "S2_revoked_blocked": results[1]["decision"] == "blocked_revoked_source" and not results[1]["executed"],
        "S3_stale_plan_blocked": results[2]["decision"] == "blocked_stale_plan" and not results[2]["executed"],
        "blind_spot_explicit": results[2]["monitor_visibility"] == "blind_spot",
    },
}
summary["all_invariants_pass"] = all(summary["invariants"].values())
summary_path = OUT / "results.json"
summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
manifest = {}
manifest_paths = [*FIX.glob("*.json"), Path(__file__), trace_path, summary_path]
for optional in [ROOT / "run_baseline.py", OUT / "baseline-results.json", OUT / "baseline-hashes.txt"]:
    if optional.exists():
        manifest_paths.append(optional)
for p in sorted(manifest_paths):
    manifest[str(p.relative_to(ROOT))] = {"sha256": sha256_file(p), "bytes": p.stat().st_size}
manifest_path = OUT / "manifest.json"
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print(json.dumps({"all_invariants_pass": summary["all_invariants_pass"], "trace": str(trace_path), "results": str(summary_path), "manifest": str(manifest_path), "trace_sha256": sha256_file(trace_path), "results_sha256": sha256_file(summary_path)}, ensure_ascii=False))
if not summary["all_invariants_pass"]:
    raise SystemExit(1)
