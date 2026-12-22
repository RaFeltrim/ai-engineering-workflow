<div align="center">

# AI Engineering Workflow

### *Antigravity 2.0 (v2.39.0+) · Gemini 4 · Multi-Agent Swarm & Anti-AI-Slop Boilerplate*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](./LICENSE)
[![Antigravity Plugin 1.1.0](https://img.shields.io/badge/Antigravity_Plugin-1.0.0-1A73E8?style=for-the-badge)](./plugin.json)
[![Gemini 4 Ready](https://img.shields.io/badge/Gemini_4-Neon_%7C_Hydrogen-34A853?style=for-the-badge)](./docs/ANTIGRAVITY_2_GEMINI_4_REFERENCE.md)

**Reusable production boilerplate and Antigravity 2.0 plugin packaging Plan/Execute engineering, `/swarm` multi-agent orchestration with independent Verification Gates, Anti-AI-Slop Audit v2, GitHub Projects v2 Kanban/Roadmap traceability, and automated CI hygiene.**

</div>

---

## Status (17/12/2026) — verificado vs. claim

Revisão de portfólio em 17/12/2026, **sem executar código deste repo**. O que foi conferido foi a
estrutura real no GitHub; o restante abaixo é claim do autor, ainda não revalidado nesta revisão.

**Verificado na estrutura (17/12/2026):**

- `plugin.json` presente, `version: 1.0.0`, licença MIT declarada; `LICENSE` (MIT) na raiz.
  (Badge/texto deste README diziam `1.1.0`; corrigidos para `1.0.0`, que é o valor do manifest.)
- 4 skills em `skills/` (`workflow-bootstrap`, `swarm-orchestrator`, `anti-ai-slop-audit`,
  `github-traceability`), 3 agentes em `agents/` (`workflow-architect`, `slop-auditor`,
  `gate-verifier`), `rules/`, `hooks.json`, 4 scripts em `scripts/`, `templates/` (CI Python/Node,
  kickoff, board, gitignore), `docs/` (referência Antigravity/Gemini e catálogo de skills externas).
- Testes presentes em `tests/test_scripts.py` e workflow em `.github/workflows/ci.yml`
  (existência conferida; resultado de CI não foi revalidado nesta revisão).

**Claim do autor — não verificado nesta revisão:**

- Compatibilidade/versões citadas (Antigravity 2.0 `v2.39.0+`, CLI `v1.5.16+`, "Gemini 4",
  modelos Neon/Hydrogen) e o comportamento de `/swarm`/Verification Gates em uso real.
- "`agy plugin validate --strict` clean (0 erros, 0 warnings)", "battle-tested"/"production",
  e a curadoria de "40 skills externas vetadas" em `docs/EXTERNAL_SKILLS_CATALOG.md`.
- Para validar: rodar os comandos de *Local Verification & Testing* abaixo na sua máquina e
  conferir o run mais recente de CI na aba Actions.

**Rodar os testes localmente:**

```bash
git clone https://github.com/RaFeltrim/ai-engineering-workflow.git
cd ai-engineering-workflow
python -m unittest discover -s tests -v
python scripts/check_repo_hygiene.py
python scripts/check_links.py
# opcional, requer Antigravity CLI instalada:
agy plugin validate --strict .
```

---

## Why This Boilerplate Exists

LLMs generate features quickly — and silently ship **AI Slop**: orphaned Chrome/driver processes outside `finally`, silent `catch` blocks exiting `0`, leaked personal machine paths (`C:\Users\...`), committed cache folders, `package-lock.json` accidentally blocked in `.gitignore`, circular imports in domain layers, and fake mock tests.

This repository packages a battle-tested workflow into **both**:
1. A **GitHub Repository Template** ready to clone via **Use this template**; and
2. A **`agy plugin validate --strict` clean Antigravity `1.0.0` Plugin** (`skills/`, `agents/`, `rules/`, `hooks.json`, `scripts/`).

---

## Quickstart (2 Ways to Use)

### Option A — Install as an Antigravity Plugin (Available Across Any Project)

```bash
# 1. Install directly from GitHub via Antigravity CLI (v1.5.16+)
agy plugin install https://github.com/RaFeltrim/ai-engineering-workflow

# 2. Or clone locally, validate strictly, and install
git clone https://github.com/RaFeltrim/ai-engineering-workflow.git
agy plugin validate --strict ./ai-engineering-workflow
agy plugin install ./ai-engineering-workflow
```

Once installed, invoke skills in chat via `/workflow-bootstrap`, `/swarm-orchestrator`, `/anti-ai-slop-audit`, `/github-traceability`, or launch dedicated custom agents (`agy --agent workflow-architect`, `agy --agent slop-auditor`, `agy --agent gate-verifier`).

### Option B — Start a New Repo Using This Template

Click **Use this template** on GitHub, copy [`templates/project-gitignore.template`](./templates/project-gitignore.template) and the appropriate CI template ([`templates/ci-python-ddd.yml`](./templates/ci-python-ddd.yml) or [`templates/ci-node-web.yml`](./templates/ci-node-web.yml)), then paste [`templates/day0-kickoff-prompt.md`](./templates/day0-kickoff-prompt.md) on Day 0 in Antigravity 2.0.

---

## The 6-Phase Production Architecture

```text
[0. Discovery & Plan]   /grill-me + /plan (Gemini 4 Neon / Orchestrator) -> implementation plan
          │
          ▼
[1. Day-0 Hygiene & CI] Lockfiles tracked + check_repo_hygiene.py + check_links.py + ci.yml
          │
          ▼
[2. Parallel /swarm]    Writers in workspace="share" (Gemini 4 Hydrogen) + numbered Board (#01..#N)
          │
          ▼
[3. Shift-Left QA Gate] Independent verifier in workspace="inherit" with veto power + Fakes tests
          │
          ▼
[4. Anti-AI-Slop Audit] 5-Pillar Audit v2 (scope triage, domain purity, seen/CQRS, finally, metadata)
          │
          ▼
[5. Traceability & Ship] Clean merge + CI green + GitHub Project v2 Kanban/Roadmap + Release
```

---

## What Is Included

| Component | Path | Purpose |
| :--- | :--- | :--- |
| **Plugin Manifest & Logo** | [`plugin.json`](./plugin.json) · [`assets/logo.svg`](./assets/logo.svg) | Valid Antigravity `1.1.0` plugin metadata and 256×256 icon. |
| **Skills (Progressive)** | [`workflow-bootstrap`](./skills/workflow-bootstrap/SKILL.md) · [`swarm-orchestrator`](./skills/swarm-orchestrator/SKILL.md) · [`anti-ai-slop-audit`](./skills/anti-ai-slop-audit/SKILL.md) · [`github-traceability`](./skills/github-traceability/SKILL.md) | Reusable multi-step runbooks for the 6-phase lifecycle, `/swarm` Teams, Audit v2, and GitHub Projects v2. |
| **Custom Agents** | [`workflow-architect`](./agents/workflow-architect.md) · [`slop-auditor`](./agents/slop-auditor.md) · [`gate-verifier`](./agents/gate-verifier.md) | Ready-to-use read-only architect, Anti-AI-Slop auditor, and Shift-Left QA gatekeeper (`agy agents`). |
| **Rules** | [`rules/AGENTS.md`](./rules/AGENTS.md) · [`rules/ddd-python-guardrails.md`](./rules/ddd-python-guardrails.md) | Always-on hygiene guardrails + Python/DDD domain purity (`self.seen`, CQRS `read_model.py`, Fake repos). |
| **Opt-in Hook Guard** | [`hooks.json`](./hooks.json) · [`scripts/hook_hygiene_guard.py`](./scripts/hook_hygiene_guard.py) | `PreToolUse` guard blocking writes containing personal machine paths or obvious secret prefixes. |
| **Portable Scripts** | [`check_repo_hygiene.py`](./scripts/check_repo_hygiene.py) · [`check_links.py`](./scripts/check_links.py) · [`setup_github_project.py`](./scripts/setup_github_project.py) | Cross-platform repository validators and idempotent GitHub Project v2 Kanban/Milestone setup. |
| **Starter Templates** | [`templates/`](./templates/) | Day-0 kickoff prompt, declarative Project v2 JSON config, Python/Node CI templates, and safe `.gitignore`. |
| **Dec 2026 Reference** | [`docs/ANTIGRAVITY_2_GEMINI_4_REFERENCE.md`](./docs/ANTIGRAVITY_2_GEMINI_4_REFERENCE.md) | Verified alignment notes for Antigravity `v2.39.0` / CLI `v1.5.16` / IDE `v2.10.0` and Gemini 4 models. |
| **External Skills Catalog** | [`docs/EXTERNAL_SKILLS_CATALOG.md`](./docs/EXTERNAL_SKILLS_CATALOG.md) | Vetted map of 40 third-party ecosystem skills (Dec 2026), relevance tiers, and adoption rules — import from source, verify license, vet before use. |
| **Padrão ECR de QA** | [`docs/PADRAO_ECR_QA.md`](./docs/PADRAO_ECR_QA.md) | Explorar como usuário real → congelar em Playwright determinístico → replay grátis na CI; triagem humana obrigatória. |
| **Boilerplate de fluxo contínuo** | [`docs/BOILERPLATE_FLUXO_CONTINUO.md`](./docs/BOILERPLATE_FLUXO_CONTINUO.md) | Loop de desenvolvimento contínuo com agentes (origem Oficina de Cabos, 21–22/12/2026): papéis, QA de 3 agentes, documentação padrão USP APOO, monetização dormente. |

---

## Local Verification & Testing

Run all checks locally (and automatically on every push via [`.github/workflows/ci.yml`](./.github/workflows/ci.yml)):

```bash
# 1. Validate Antigravity plugin schema strictly (0 errors, 0 warnings)
agy plugin validate --strict .

# 2. Repository hygiene & Markdown link checks
python scripts/check_repo_hygiene.py
python scripts/check_links.py

# 3. Run unit & structural test suite
python -m unittest discover -s tests -v

# 4. Dry-run declarative GitHub Projects v2 configurator
python scripts/setup_github_project.py \
  --config templates/project-board.example.json \
  --owner <OWNER> \
  --repo <OWNER>/<REPO> \
  --dry-run
```

---

## License

Released under the [MIT License](./LICENSE).
