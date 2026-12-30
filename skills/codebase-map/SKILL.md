---
name: codebase-map
description: Multi-agent codebase exploration and architectural mapping across functional domains with entrypoint discovery and intent-guided scoping.
---

# Multi-Agent Codebase Mapping (`/codebase-map`)

Explore an unfamiliar repository or answer an intent-scoped architectural question (for example, `/codebase-map how session auth works`) using parallel read-only `research` subagents, then synthesize a durable `codebase_map.md` onboarding guide.

## Fast-Path Gate

Inspect repository layout (`git ls-files` or top-level listing) and check scope first:
- **Zero source files:** Report cleanly and stop.
- **Small repo (`<300` lines and `<=3` files):** Map directly in the parent context without spawning subagents.

## Workflow

### 1. Scope & Domain Partitioning
1. Identify primary entrypoints (CLI commands, HTTP/RPC routes, workers, `main` modules, or package root exports for libraries/SDKs).
2. Partition the target codebase (or goal-relevant subset) into 2–5 cohesive domain clusters.
3. Present the proposed clusters and detected entrypoints and wait for user confirmation before launching subagents.

### 2. Parallel Explorer Subagents
Launch one concurrent `research` subagent per cluster via `invoke_subagent` (`TypeName: research`, `Role: Cluster Mapper [<Domain>]`, `Workspace: inherit`). Pass each subagent its domain scope, target files, detected entrypoints, and the user's goal.

Each subagent must:
1. Read target files via `view_file` in `<=800`-line chunks (strict empirical grounding; cite exported symbols with exact line ranges).
2. Emit a Domain Card covering:
   - Domain boundary (2–3 sentences).
   - Exported APIs, classes, and core data structures/schemas.
   - Internal control flow and a cluster Mermaid diagram.
   - Concurrency, idempotency, caching, or unit invariants.
3. Stop calling tools immediately after emitting the card.

### 3. Architecture Synthesis & Export
1. Synthesize all Domain Cards into a single Markdown architecture map containing:
   - **System Topology:** Top-level Mermaid diagram connecting entrypoints, core modules, and persistence/external services.
   - **Domain Breakdown:** Boundaries, entrypoints, and key exported interfaces with exact file/line links.
   - **End-to-End Dataflows:** Step-by-step traces (and sequence diagram where helpful) from entrypoints to state mutation and response.
   - **Developer Cookbook:** Goal-specific extension steps, common change recipes, and local test/lint commands.
   - **Invariants & Gotchas:** Undocumented conventions, concurrency assumptions, and environment prerequisites.
2. Save to Obsidian Vault `Projects/<project-name>/codebase_map.md` (or `codebase_map_<goal_slug>.md`; fallback: gitignored `artifacts/codebase_map.md`).
3. Post a concise chat walkthrough highlighting the overall architecture, primary entrypoints, key extension points for the user's goal, and link to the saved map.
