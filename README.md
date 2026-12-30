# Antigravity Global Agent Config (`dotagent`)

Personal global rules and custom skills for Google Antigravity (App, CLI, IDE extensions, and Remote Agents).

> [!NOTE]
> **Repository Naming vs. Installation Paths:** The repository is named `dotagent` (formerly `dotgemini`; GitHub redirects old URLs automatically). Antigravity loads global rules from `~/.gemini/AGENTS.md` and discovers skills across App, IDE, and CLI via `~/.gemini/config/skills.json`.

## Platform Support

Developed and tested on macOS and Linux (validated in CI). Windows is unsupported because the isolated environment helper relies on `fcntl` file locking and POSIX path semantics.

## Setup on a New Machine

1. **Install Antigravity CLI:**
   Download and install [Antigravity CLI](https://antigravity.google/product/antigravity-cli), then verify:
   ```bash
   agy --version
   ```

2. **Backup existing config (if any):**
   ```bash
   if [ -e "$HOME/.gemini" ] || [ -L "$HOME/.gemini" ]; then
     if [ -e "$HOME/.gemini.bak" ] || [ -L "$HOME/.gemini.bak" ]; then
       echo "Error: Both $HOME/.gemini and $HOME/.gemini.bak exist." >&2
       exit 1
     else
       mv "$HOME/.gemini" "$HOME/.gemini.bak"
     fi
   fi
   ```

3. **Clone to `~/.gemini`:**
   ```bash
   git clone https://github.com/jerrylin96/dotagent.git ~/.gemini
   ```

4. **Restore local settings and credentials (if applicable):**
   ```bash
   if [ -d "$HOME/.gemini.bak" ]; then
     mkdir -p "$HOME/.gemini/antigravity-cli" "$HOME/.gemini/config"
     [ -f "$HOME/.gemini.bak/antigravity-cli/settings.json" ] && cp "$HOME/.gemini.bak/antigravity-cli/settings.json" "$HOME/.gemini/antigravity-cli/settings.json"
     [ -f "$HOME/.gemini.bak/config/mcp_config.json" ] && cp "$HOME/.gemini.bak/config/mcp_config.json" "$HOME/.gemini/config/mcp_config.json"
     [ -f "$HOME/.gemini.bak/google_accounts.json" ] && cp "$HOME/.gemini.bak/google_accounts.json" "$HOME/.gemini/google_accounts.json"
     [ -f "$HOME/.gemini.bak/oauth_creds.json" ] && cp "$HOME/.gemini.bak/oauth_creds.json" "$HOME/.gemini/oauth_creds.json"
     [ -f "$HOME/.gemini.bak/antigravity-cli/installation_id" ] && cp "$HOME/.gemini.bak/antigravity-cli/installation_id" "$HOME/.gemini/antigravity-cli/installation_id"
   fi
   ```

*Credentials, machine-local `config/` files (except `config/skills.json`), local CLI state (`antigravity-cli/`), logs (`*.log`), subagent artifacts (`brain/`), and auto-bundled Data Cloud skills are excluded via `.gitignore`.*

---

## What's Included

### 1. Lean Global Rules (`AGENTS.md`)
* **Ponytail (Lazy Senior Dev Mode):** 7-rung YAGNI ladder, root-cause fixes with downstream consumer tracing, minimal diffs, and encoding recurring lessons in tests or linters.
* **Caveman (Terse Style):** Cuts conversational fluff (~65% fewer output tokens) in chat while keeping technical artifacts exact and applying `--unslop` plain English to external docs and PRs.
* **Proportional Engineering Workflow:** Respects existing worktrees and feature branches in place, blocks direct mutations on protected branches, scales planning/TDD/review ceremony to task size, and enforces empirical grounding.
* **No `GEMINI.md` Symlink:** Antigravity discovers `AGENTS.md` natively across CLI, App, IDE, and Remote Agents; omitting a `GEMINI.md` symlink avoids duplicate rule injection.

### 2. App, IDE, and CLI Skill Discovery (`config/skills.json`) & Plugins/MCPs
* `config/skills.json` registers `~/.gemini/skills` so personal skills load in Antigravity App and IDE extensions in addition to Antigravity CLI.
* No custom MCP servers are bundled in this repository. Official Antigravity OAuth plugins (`gcalendar`, `gdocs`, `gdrive`, `gmail`, `gsheets`, `gslides`, `github`) handle Google Workspace and GitHub integrations natively; machine-local MCP servers belong in `~/.gemini/config/mcp_config.json` (gitignored).

### 3. Isolated Execution Environments (`scripts/`)
* `setup_review_env.py` and `run_in_env.py` bootstrap CPU-compatible testing and linting virtual environments under `~/.gemini/tmp/<workspace-hash>` via `uv` (dependency isolation only, not a security sandbox). The repository itself requires zero external runtime Python packages.

### 4. Custom Skills (`skills/`)
* `adversarial-review`: Isolated worktree diff, test, linter, LaTeX, and scientific code review (`/adversarial-review`). Resolves local/remote branches or fork PRs (`#42` or PR URL) into `~/.gemini/tmp/worktrees/` without touching your active checkout.
* `explain-diff`: Interactive, read-only walkthrough explaining changes across topic-by-topic synthesis (`[t]`), chronological commit-by-commit narrative (`[c]`, shown for multi-commit changesets and omitted for single-commit changesets), and file-by-file diffs (`[f]`) (`/explain-diff`).
* `codebase-audit`: Parallel multi-agent review and cross-boundary contract audit for large diffs (>300 LoC) and whole repositories (`/codebase-audit`).
* `codebase-map`: Parallel multi-agent architecture discovery and living `codebase_map.md` generator (`/codebase-map`).
* `catchmeup`: Executive time-window repository summary (`1d`, `1w`, `2w`, `1mo`) with commit themes, signoff trailer auditing, and interactive drill-downs (`/catchmeup`).
* `benchmark-checklist`: 7-question verification gate before running benchmarks or claiming speedups, latency/throughput gains, or perf regressions.
* `math-proof-audit`: Formal LaTeX derivation alignment and numerical edge-case red-teaming for mathematical and statistical code (`/showproof`).
* `prose-editor`: Advisory prose, paper, and documentation review using schema-validated Suggestion Cards and `--unslop` mode (`/edit-prose`, `/prose`).
* [`git-signoff`](skills/git-signoff/SKILL.md): Opt-in Socratic comprehension interview (`--explain`, `--practice`, or GSA trailer attestation via `/git-signoff`) for shared or high-stakes repositories.

## Running Tests

```bash
python3 scripts/run_tests.py
```

Initializes the isolated test environment via `uv` and runs all skill and helper test suites with `pytest` and `importlib` import mode.
