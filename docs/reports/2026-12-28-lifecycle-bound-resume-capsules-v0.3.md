# Lifecycle-Bound Resume Capsules for Lost-History Agent Recovery

Status: publication candidate, not yet uploaded.

## Problem

Long-running agent sessions can lose or invalidate the history needed to continue a task. A short reminder may recover a direction while leaving the actual deliverable, last correction, acceptance criteria, or evidence boundary missing.

## Artifact

This work implements a bounded recovery contract with four layers:

1. **Light capsule** for restoring direction and constraints while waiting for missing material.
2. **Full capsule** containing the task summary, input summary, last correction, deliverable, acceptance conditions, permitted actions, stop conditions and evidence summary.
3. **Lifecycle invalidation** that expires a capsule when an admitted message, branch, goal, evidence or binding changes.
4. **External evidence ledger** that binds the capsule to a session, goal, checkpoint event, message revision and evidence digest.

The trusted `SessionStart` hook fails closed when the capsule, lifecycle state or external ledger no longer agree.

## Evidence

- 106 local regression tests passed.
- Three separate cold-recovery runs used a real Codex model after transcript truncation.
- Each run restored the intended recommendation, key evidence and a condition that would change the recommendation.
- A coordinator appended three ledger entries and recovered a pending receipt after an injected post-replace interruption.
- Workspace-level capsule, state and evidence rewrites were rejected by the external ledger binding.
- A temporary ledger rotation and rollback passed in an isolated copy.

## Scope and limits

The evidence comes from an isolated macOS Codex App Server environment with synthetic tasks. It does not establish arbitrary-task reliability, cross-device recovery, concurrent production writes, or resistance to a system administrator. The work has not been enabled in the daily Codex environment.

## Attribution boundary

AI tools assisted with implementation, analysis, test construction and evidence formatting. The artifact does not claim that AI-assisted work was independent hand-written engineering, nor does it claim adoption by Codex or any upstream project.

## What this demonstrates

When a complete, bound capsule exists, a real model can recover a bounded internal deliverable after the original transcript has been removed. When the capsule or evidence binding is stale, recovery stops instead of silently continuing from old state.

## What remains open

Production integration, a long-running checkpoint writer, formal ledger rotation, concurrency, cross-device trust, and the current project drift warning remain open.
