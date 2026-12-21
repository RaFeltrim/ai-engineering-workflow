# Day-0 Kickoff Prompt (Copy into Antigravity 2.0 Chat)

```markdown
Let's initialize <PROJECT_NAME> using our AI Engineering Workflow boilerplate:

1. Start in /plan (or /grill-me if requirements have ambiguities) using a deep reasoning model (Gemini 4 Neon / Orchestrator):
   - Lock domain boundaries (pure `domain.py` / POPOs, `AbstractRepository`, `AbstractUnitOfWork` with `self.seen` event tracking, CQRS `read_model.py`, zero circular imports in `messages.py`).
   - Include `scripts/check_repo_hygiene.py`, `scripts/check_links.py`, `.github/workflows/ci.yml`, and committed lockfiles (`uv.lock` / `poetry.lock` / `package-lock.json`) in Commit #1.

2. Execute implementation via /swarm:
   - Spawn parallel writers on Gemini Helium where available (fallback: Gemini 4 Hydrogen) with `workspace: "share"` (for concurrent edits without conflict) and an independent `verifier` on `workspace: "inherit"` with mandatory Gate approvals posted on the Board (`#seq`).
   - Require `FakeRepository` + `FakeUnitOfWork` unit tests before integration/E2E suites, and strict `finally` resource cleanup (`await browser?.close()`, `driver.quit()`).

3. If running Remote Agents: set Remote permissions to Request Review first (never the Turbo default), keep secrets as network secrets, and commit `.agents/environment.json`. Scheduled cloud Automations require Google AI Pro/Ultra — do not plan them on Free/Plus.

4. Before final release:
   - Run the Anti-AI-Slop Audit v2 skill across the repository and resolve any `file:line` findings.
   - Verify CI is green on `main` and optionally run `scripts/setup_github_project.py` to publish full Kanban/Milestone/Swarm Board traceability.
```
