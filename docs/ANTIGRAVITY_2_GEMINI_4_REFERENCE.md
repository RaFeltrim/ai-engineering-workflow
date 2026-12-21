# Antigravity 2.0 & Google Gemini 4 Alignment Reference (December 8, 2026)

This repository and plugin bundle are aligned with the official Antigravity platform releases and Google Gemini 4 model ecosystem verified as of **December 8, 2026**.

---

## 1. Antigravity Platform Releases Verified

| Surface | Verified Version (08/12/2026) | Key Features Integrated into This Workflow |
| :--- | :--- | :--- |
| **Antigravity App** | `v2.39.0` *(Dec 8, 2026)* | Local Conversation Forking (`Fork in Current Folder` / `Fork in New Git Worktree`), **Agent Plugins `1.1.0`** (`hooks.json` + MCP `1.1.0`), **Remote Swarms** (remote Swarm panel, live browser preview, local skill upload), Consolidated `Request Review` / `Auto` / `Turbo` permission presets, Personal Gemini API keys, Settings Search (`Ctrl+Alt+,`). |
| **Antigravity CLI (`agy`)** | `v1.5.16` *(Nov 24, 2026)* | Live step checklist (`update_steps`), `-r` / `--resume <id>`, user-global discovery in `~/.agents/skills`, `agy plugin validate --strict`, `agy plugin install`, `agy agents`, `agy --agent <name>`. |
| **Antigravity IDE** | `v2.10.0` *(Dec 4, 2026)* | Subagent launch grouping, `Ctrl+Enter` send option, **Download Logs for Support**, step checklist visibility improvements. |
| **Antigravity Python SDK** | `antigravity-sdk-python` *(Apache 2.0)* | Programmatic agent leasing, Pydantic structured outputs, media primitive tool returns (`Image`, `Audio`, `Video`, `Document`), `ToolCall.canonical_path` anti-traversal normalization, deterministic subprocess teardown. |

---

## 2. Google Gemini 4 Model Routing Guide

| Model Tier | Best Fit in Workflow | Notes (Dec 2026) |
| :--- | :--- | :--- |
| **Gemini 4 Neon** | Planning (`/plan`), Architecture Blueprints, Anti-AI-Slop Audit v2, `verifier` Gates | High-depth reasoning and complex coding accuracy without top-tier frontier latency penalties. |
| **Gemini Helium** | Preferred executor for parallel `/swarm` workers where available | Google claims up to 30% less quota per task and 40% lower cancellation vs Hydrogen (vendor figures, Dec 2026 — measure with `/usage`). |
| **Gemini 4 Hydrogen** | Fallback executor for `/swarm` workers | Adaptive thinking with high execution speed for multi-agent worktrees and background tasks. |
| **Gemini 4 Carbon** | Standard execution turns, documentation, routine maintenance | Baseline Gemini 4 tier (`gemini-4-argon` deprecated mid-December 2026, routing into Carbon/Neon standards). |
| **Orchestrator Mode** | End-to-end automated Plan → Execute turns | Automatically splits deep planning model turns from faster execution model turns. |
| **Gemini 4 Live / Nano Banana 3** | Voice handoff (`Live`) & transparent/layered UI assets (`Nano Banana 3`) | Real-time native audio + layered SVG/PNG/8K asset workflows. |

---

## 3. Choosing the Right Multi-Agent Engine

| Primitive | Best For | Workspace Isolation | Synchronization |
| :--- | :--- | :--- | :--- |
| **`/swarm`** (`swarm` tool + Board) | Teams collaborating across interdependent slices with an independent `verifier` Gate | `share` (parallel worktree per writer) or `branch` (isolated clone); `inherit` for readers/verifiers | Numbered shared Board (`#01..#N`) + zero-token `swarm_wait` (supports Local & Remote Swarms in `v2.39.0`) |
| **`invoke_subagent`** | Targeted 1-to-1 delegation (`research`, `browser`, `workflow-architect`, `slop-auditor`) | `inherit`, `share`, or `branch` | Automatic reactive wakeup (`send_message`) |
| **`run_workflow`** | Programmatic fan-out/fan-in over dozens of files/modules using Python (`parallel`, `pipeline`, `phase`) | Managed per workflow step | Code-driven aggregation |

---

## 4. Antigravity Plugin `1.1.0` Validation Compliance Checklist

This bundle passes `agy plugin validate --strict .` cleanly by adhering to:
- Package-level `plugin.json` using lowercase `kebab-case` (`ai-engineering-workflow`) without reserved vendor prefixes (`Antigravity*`, `Gemini*`, `Claude*`, `Cursor*`).
- Matching `skills/<name>/SKILL.md` frontmatter `name` to each parent directory.
- Keeping template project configs cleanly under [`templates/`](../templates/) rather than leaving shadowing `AGENTS.md` files at the plugin root (the always-on rule sits at [`rules/AGENTS.md`](../rules/AGENTS.md)).
- Using comma-separated string `globs` in [`rules/ddd-python-guardrails.md`](../rules/ddd-python-guardrails.md).
- Wrapping [`hooks.json`](../hooks.json) event arrays in a named hook group using portable relative script paths (`./scripts/...`).

---

## 5. Update 21/12/2026 — Antigravity 2.42.0

Verified against the official Antigravity docs (Get started / Remote Agents) and 9to5Google coverage of 20/12/2026:

- **Remote Agents on all personal plans**, including Free, Plus and Pro trial (previously paid AI Pro/Ultra). Cloud projects attach GitHub repos, Drive files or uploads and keep running with the local machine off.
- **Scheduled cloud Automations are still paid**: Google AI Pro/Ultra or an eligible team plan. Free/Plus do not include them.
- **Default remote permission is Turbo** (runs commands without approval). This workflow requires **Request Review** before connecting any repository.
- **Network secrets over environment variables**: network secrets are injected only on outbound requests to allowed hosts and are never exposed inside the environment.
- **Custom UI themes (`/theme`)**: the agent scaffolds/previews/packages a theme plugin from a prompt. Cosmetic and quota-consuming — out of scope for this engineering workflow; if used, keep static backgrounds and high contrast for legibility.
