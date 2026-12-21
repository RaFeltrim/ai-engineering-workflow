---
name: swarm-orchestrator
description: >-
  Operational playbook for running multi-agent /swarm teams (local or Remote
  Swarms in Antigravity 2.39.0+) with isolated workspaces, shared numbered message
  boards, zero-cost swarm_wait synchronization, verification gates, and safe cleanup.
---

# Swarm Orchestration Playbook (`/swarm`)

Use this skill ONLY when the user explicitly activates `/swarm` or an existing conversation already has an active swarm. For single delegated tasks, use `invoke_subagent` instead.

## 1. Roster & Workspace Isolation Design

| Role Pattern | Suggested Model | `workspace` | Responsibility |
| :--- | :--- | :--- | :--- |
| `architect` | `pro` / Gemini 4 Neon | `inherit` | Contracts, ADRs, API/model alignment (read-only). |
| `domain-dev`, `adapters-dev`, `frontend-dev` | Gemini Helium (fallback: Hydrogen) / `inherit` | `share` | Parallel implementation in isolated repo copies (prevents edit races). |
| `experiment-*` | `inherit` | `branch` | Isolated clone for high-risk spikes or schema prototypes. |
| `verifier` | `inherit` / Gemini 4 Neon | `inherit` | Independent QA & cross-level consistency gates with **veto power**. |
| `publisher` | `inherit` | `inherit` | Packaging, docs/link checks, final pre-push gate, git commit/push. |
| `monitor` | `flash` / `inherit` | `inherit` | Optional watchdog timer that detects stalls and pings the blocker owner. |

**Rule of thumb:** Writers working concurrently **always** use `workspace: "share"` or `"branch"`; readers, verifiers, and publishers stay on `workspace: "inherit"`. Use `fork: "<member>"` only when a helper genuinely needs the prior exploration history.

## 2. Board Protocol & Gate Discipline

1. **Name the swarm first:** Call `swarm` `title` and check `swarm_pane` guidance before adding workers.
2. **Explicit briefs:** Every worker starts with zero conversation history unless forked. Its brief MUST state: exact file ownership, constraints, how to verify completion, and which Board sequence/mentions to post back.
3. **Zero-token sleep:** Workers waiting for review or dependencies call `swarm_wait(since=<last_seen_seq>)` instead of polling.
4. **Immutable Gate Citations:** Every handoff and gate verdict lives on the Board (`#01`, `#02`, ...):
   - Author posts artifacts + self-test output → mentions `@verifier`.
   - `verifier` executes independent validation commands and posts `[Gate N APPROVED]` or `[Gate N REJECTED: <exact file:line issue>]`.
   - Downstream phases stay blocked until the Gate passes.

## 3. Remote Swarms (Antigravity `v2.39.0+`)

- Antigravity `v2.39.0` supports **Remote Swarms** with live swarm panel inspection, interactive terminal, live browser preview, and remote skill upload.
- Keep all scripts inside the repository portable (`Path(__file__).resolve().parents[1]`, no personal filesystem paths or local-only Chrome executables) so local and remote swarm workers run identically.
- **Remote Agents (2.42.0, Dec 2026)** are available on all personal plans, including Free. Free gets the cloud environment, not extra quota; scheduled cloud Automations still require Google AI Pro/Ultra (or an eligible team plan) — never promise them on Free/Plus.
- **Permission gate:** set Remote permissions to **Request Review** before connecting a repository. The default Turbo preset runs commands without approval and is forbidden in this workflow.
- **Secrets:** use network secrets (injected only on outbound requests to allowed hosts), never plain environment variables readable inside the remote environment.
- **Portable setup:** commit `.agents/environment.json` plus `AGENTS.md` and `.agents/skills/` so a remote session starts identical to a local one.
- **Quota discipline:** `/swarm` burns quota faster than one conversation. Prefer Helium for executor workers where available (Google claims up to 30% less quota than Hydrogen — vendor figure, measure with `/usage` on your own tasks before standardizing).

## 4. Safe Landing & Teardown

1. **Land work before killing:** Merge or integrate all edits from `share`/`branch` workers into the coordinator workspace and run the full verification suite on the integrated state.
2. **Terminate cleanly:** Call `swarm` `kill` only after work is landed (`kill` permanently destroys the worker and deletes its `share`/`branch` workspace).
3. **Record traceability:** Cite the exact Board sequence range (`Boards #01–#N`) and Gate numbers in PR descriptions, GitHub Issues, and Project v2 `Board / Gate Ref` fields.
