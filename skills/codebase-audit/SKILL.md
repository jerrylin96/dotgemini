---
name: codebase-audit
description: Multi-agent adversarial codebase review and deep audit across functional clusters with cross-boundary contract validation and blast-radius scorecards.
---

# Multi-Agent Adversarial Codebase Audit (`/codebase-audit`)

Partition large diffs (>300 LoC or >5 files) or whole repositories into functional subsystems, run parallel reviewer subagents with isolated context windows, and synthesize cross-boundary contract checks into a blast-radius scorecard.

## Fast-Path Gate

Check scope first (`git diff --stat <base>...HEAD` for branch diffs, or repository file listing for `--repo`). If a diff is `<=300` lines and `<=5` files, do not spawn multiple subagents; delegate directly to [`adversarial-review`](../adversarial-review/SKILL.md).

## Workflow

### 1. Semantic Partitioning & Confirmation
1. Group changed or target files into 2–5 cohesive domain clusters (pairing each cluster with its matching test paths).
2. Present the proposed cluster partition (domain name, file count, line volume, test target) and wait for user confirmation before launching subagents.

### 2. Parallel Subagent Dispatch
Launch one concurrent `self` subagent per cluster via `invoke_subagent` (`TypeName: self`, `Role: Cluster Auditor [<Domain>]`, `Workspace: inherit`). Pass each subagent a concise context block listing:
- Domain scope, target source files, and associated test suite.
- Test command: `python3 ~/.gemini/scripts/run_in_env.py <worktree_path> pytest <cluster_tests> -o cache_dir=/tmp/pytest_cache_<cluster_id>`.
- Active constraints: local laptop execution, empirical `file:line` grounding, max 10 prioritized findings.

Each subagent must:
1. Run its cluster tests first via `run_in_env.py`.
2. Read target files and diffs in `<=800`-line chunks via `view_file` (no truncated stdout guesses).
3. Emit a structured Audit Card:
   - `VERDICT: [APPROVE | NEEDS_REVISION | REJECT]`
   - Prioritized findings (`P0 Blocker`, `P1 High`, `P2 Polish`) backed by exact `file:line` citations, empirical traces, and suggested diffs.
   - `### Cross-Boundary Contract Flags`: modified exported symbols, signature changes, schema shifts, or external-module assumptions.
4. Stop calling tools immediately after emitting the card.

### 3. Synthesis, Cross-Boundary Check & Blast Radius
1. Inspect cross-cluster callers for every flagged exported symbol, schema, or unit/coordinate convention.
2. Evaluate downstream blast radius across:
   - Model checkpoints and training runs (weight invalidation, numerical divergence).
   - Preprocessed datasets and cached pipelines.
   - Scientific metrics and publication figures.
   - Production APIs and interface contracts.
3. Save the full scorecard (`P0/P1/P2` findings, Cross-Boundary Contract Matrix, Blast Radius table, and remediation checklist) to Obsidian Vault `Projects/<project-name>/audit_report_<date>.md` (fallback: gitignored `artifacts/audit_report_<date>.md`).
4. Post a concise chat summary with the overall verdict, per-cluster breakdown, top `P0`/`P1` items, and link to the saved report.
