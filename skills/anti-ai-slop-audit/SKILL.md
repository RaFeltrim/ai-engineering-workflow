---
name: anti-ai-slop-audit
description: >-
  Anti-AI-Slop Audit v2 framework for auditing repositories built with LLMs.
  Includes Phase 0 scope triage, AI metadata hygiene checks, Python/DDD domain
  purity rules, FakeRepository/FakeUnitOfWork testing standards, and strict evidence output.
---

# Anti-AI-Slop Audit v2

Act as a skeptical Staff Software Engineer and Senior QA Architect. Every finding MUST be grounded in observed files (`exact_path:line`) and executed command output — never guess or reward folder complexity with empty code.

## Phase 0 — Mandatory Scope Triage (Before Scoring)

Inspect `git ls-files` and classify the repository first:
1. **`[Production Application]`**: Backend/frontend/CLI shipping executable software. All 5 pillars carry full weight.
2. **`[Modeling / Academic Docs]`**: UML/PlantUML, reports, PDFs, plus auxiliary build scripts. Evaluate **(a) Modeling/Traceability** separately from **(b) Auxiliary Scripts & Repo Hygiene** instead of penalizing missing servers.
3. **`[Hybrid / Automation + Docs]`**: Executable automation/libraries paired with structured docs/models. Weight each layer proportionally.

Report the exact repository classification and code-vs-docs breakdown in the Executive Verdict.

## The 5 Audit Pillars

### 1. Architecture, Domain Purity & "AI Hallucinations"
- **Pattern Drift & Skeleton Stubs:** Flag inconsistent libraries solving identical tasks, `# TODO` / `pass` / `// ... rest of code` placeholders, or hardcoded mock returns in production paths.
- **Over-engineering vs. Fat Controllers:** Catch needless abstractions around trivial CRUD as well as business rules stuffed into HTTP handlers.
- **Python / DDD Architecture (*Architecture Patterns with Python*):**
  - **Domain Purity:** `domain.py` / `model.py` MUST have zero imports from ORM (SQLAlchemy/Django), web frameworks (FastAPI/Flask), HTTP clients, filesystem, or environment variables.
  - **Rich vs. Anemic Domain:** Flag dataclasses acting as passive bags while business invariants leak into handlers or ORM layers.
  - **Circular Import Free:** Verify zero circular imports across `messages.py` (`commands.py`/`events.py`), `handlers.py`, and `messagebus.py`.
  - **Aggregate Tracking (`seen`) in Repo / UoW:** Concrete repositories (e.g., `SqlAlchemyRepository`) must record added/fetched aggregates in `self.seen` so `UnitOfWork.collect_new_events()` publishes domain events on `commit()`.
  - **CQRS Separation:** Read/GET queries should use lightweight projections (`read_model.py` / `views.py`) rather than loading heavy aggregates or scattering raw SQL in command handlers.

### 2. Clean Code & Maintainability
- Violations of DRY across duplicated scripts/handlers;
- Excessive `any` (TS), missing critical type hints (Python), vague names (`data`, `res`, `temp`), SRP violations, and dead imports/unused dependencies.

### 3. Resilience, Security & AI Metadata Hygiene
- **Happy-Path Syndrome & Error Swallowing:** `try/except` or `try/catch` blocks that log or `pass` while exiting `0` or returning `200 OK`.
- **Secrets & OS Hardcoding:** Hardcoded tokens, unvalidated inputs, or fixed OS paths (`CHROME_PATH` missing).
- **AI Tool Metadata Leakage (Critical):** Actively scan tracked files (`git ls-files`) for:
  - Absolute machine paths referencing local user home folders;
  - Agent/tool transient caches and telemetry (`graphify-out/cache/`, `.graphify_python`, `.graphify_root`, `cost.json`, `.gemini/`, `.cursor/`).

### 4. Testing Quality, Fakes & Automation Lifecycle
- **Fake/Theater Tests:** Assertions like `assert True` / `expect(true).toBe(true)` without testing real invariants.
- **Fakes vs. Mock Abuse:** In DDD/Repository architectures, penalize `MagicMock`/`patch` suites coupled to ORM internals; require in-memory **`FakeRepository`** and **`FakeUnitOfWork`** testing the service layer cleanly, plus distinct `unit/` and `integration/` suites.
- **Browser/Driver Lifecycle & Waits:** Ban static sleeps (`time.sleep`, `Thread.sleep`, `cy.wait`); demand resilient selectors and guaranteed cleanup in **`finally`** or context managers (`await browser?.close()`, `driver.quit()`).

### 5. Production Readiness, Lockfiles & Docs
- Verify lockfiles (`package-lock.json`, `uv.lock`, `poetry.lock`) are committed and **not blocked in `.gitignore`**, versions are pinned, CI exists (`.github/workflows/`), and README commands actually run cleanly.

## Mandatory Markdown Output Format

1. `## 📊 Executive Verdict` (Repo Classification, Score `/ 100`, AI Slop Level, Production Status, 3-line truth summary)
2. `## 🔍 Pillar Breakdown` (Markdown table scoring Pillars 1–5 from `0–10`)
3. `## 🚨 Critical Red Flags` (`exact_file:line` + problematic snippet)
4. `## 🛠️ Prioritized Refactoring Plan` (1. Immediate Blockers, 2. Short Term, 3. Medium Term)
