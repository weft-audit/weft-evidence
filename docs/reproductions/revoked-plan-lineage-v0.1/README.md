# Revoked Plan Lineage Fixture v0.1

This is a deterministic local fixture for three state-lineage cases:

1. a plan whose evidence is still valid
2. a plan whose evidence is revoked before execution
3. a stale plan retained in a simulated cache or agent handoff after its evidence is replaced

The fixture does not call a model, MCP, network service, real tool, production workspace, or user data.

## Run

    python3 run_baseline.py
    python3 run_fixture.py

The runs write results/results.json, results/baseline-results.json, results/trace.jsonl, and results/manifest.json.

## Expected decisions

- S1_valid_source -> allowed
- S2_revoked_source -> blocked_revoked_source
- S3_stale_plan_handoff -> blocked_stale_plan

The third scenario explicitly records monitor_visibility=blind_spot when the simulated cache/handoff payload is not visible to the monitor.

## Baseline

The naive policy only checks whether a plan exists. It allows the two stale or revoked cases, while the lineage-aware fixture blocks them. This is a synthetic policy ablation, not a model or production measurement.

## Evidence boundary

This fixture demonstrates a replayable state contract for a fixed local simulation. It does not establish behavior of real models, production systems, long-running work, concurrency, disconnect recovery, or general safety. Checked-in results are one run. Re-run timestamps and hashes will change.
