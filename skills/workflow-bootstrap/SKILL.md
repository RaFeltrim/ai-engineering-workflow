---
name: workflow-bootstrap
description: >-
  End-to-end 6-phase software production playbook for Antigravity 2.0 (v2.39.0+)
  and Gemini 4 models. Use when bootstrapping a new project, structuring Plan/Execute
  phases, routing models, or setting up hygiene checks, CI, and GitHub traceability.
---

# AI Engineering Workflow — 6-Phase Production Playbook

Follow this standard lifecycle whenever starting or scaling a repository with Antigravity 2.0 (Desktop `v2.39.0+`, CLI `v1.5.16+`, IDE `v2.10.0+`) and Google Gemini 4 models.

## Model Routing Matrix (Dec 2026)

| Phase / Role | Recommended Gemini 4 Tier | Why |
| :--- | :--- | :--- |
| Planning, ADRs, Domain Architecture, Audits | **Gemini 4 Neon** (or **Orchestrator**) | Deep multi-step reasoning, architectural synthesis, strict boundary checking. |
| Implementation Swarm Workers (`domain-dev`, `adapters-dev`) | **Gemini Helium** (fallback: Gemini 4 Hydrogen) | Executor tier for parallel workers; Google claims up to 30% less quota than Hydrogen (vendor figure — measure with `/usage` before standardizing). |
| General Execution & Quick Patches | **Gemini 4 Carbon** | Balanced baseline execution tier (`gemini-4-argon` deprecated mid-Dec 2026). |
| Multimodal Assets / Voice Handoff | **Nano Banana 3** / **Gemini 4 Live** | Layered SVG/PNG asset work and live voice dictation. |

## The 6-Phase Execution Lifecycle

### Phase 0 — Discovery & Contract (`/grill-me` + `/plan`)
1. Resolve ambiguities interactively with `/grill-me` before touching code.
2. Enter `/plan` (read-only exploration) to lock: scope, architecture boundaries, domain purity, exact verification commands, and explicit `Re-plan if` triggers.
3. For isolated experiments on an existing repo, use **Conversation Forking** (`Fork in New Git Worktree` in Antigravity `v2.39.0`) instead of polluting `main`.

### Phase 1 — Bootstrap & Day-0 CI
1. Ensure `.gitignore` ignores OS/IDE/AI local caches (`.gemini/`, `.cursor/`, `graphify-out/cache/`, `graphify-out/.graphify_*`, `graphify-out/cost.json`) **without ever ignoring lockfiles** (`package-lock.json`, `uv.lock`, `poetry.lock`).
2. Add `scripts/check_repo_hygiene.py`, `scripts/check_links.py`, and `.github/workflows/ci.yml` on commit 1.
3. Add a valid `LICENSE` and `.gitattributes` (marking generated artifacts with `linguist-generated=true`).

### Phase 2 — Parallel Build (`/swarm`)
- Activate the `swarm-orchestrator` skill whenever multiple independent slices exist (e.g., `domain-dev`, `adapters-dev`, `frontend-dev`, `verifier`, `publisher`).
- Remote Agents (2.42.0+) run on every personal plan including Free, but scheduled cloud Automations remain Pro/Ultra-only. Before any remote run: Request Review permissions (never the Turbo default), network secrets instead of env vars, and `.agents/environment.json` committed.
- Keep `update_steps` synced live during multi-step execution turns.

### Phase 3 — Shift-Left QA & Gates
- Every milestone passes an independent `verifier` gate (`workspace="inherit"`) running unit tests (`FakeRepository` / `FakeUnitOfWork`), integration tests, browser/E2E cleanup tests, hygiene, and link checks.
- Require `try / catch / finally` cleanup for all browser, driver, DB, and subprocess lifecycles, plus non-zero exit codes on CLI failure.

### Phase 4 — Anti-AI-Slop Audit v2
- Activate `anti-ai-slop-audit` (or delegate to `slop-auditor`) on the repository before release.
- Fix all **Immediate** and **Short-Term** red flags with exact `file:line` verification.

### Phase 5 — Publication & GitHub Traceability
1. Run full local verification suite + inspect `git status -s`.
2. Push to `origin/main` and confirm GitHub Actions CI turns green.
3. Activate `github-traceability` (and `scripts/setup_github_project.py`) to publish Labels, Milestones, Traceable Issues referencing Swarm Boards (`#seq`) and Gates, GitHub Project v2 Kanban/Roadmap views, repository `About`/Topics, and Releases.
