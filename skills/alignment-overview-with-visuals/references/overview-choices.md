# Overview Chapter Patterns (Domain-Adaptive Walkthroughs)

An `overview.html` walkthrough is for a **cold-start reader** (teammate, reviewer, or coding agent) who was never in your chat. Show concrete architecture, contracts, schemas, traces, and guardrails — never generic `Input -> Process -> Output` boxes or leftover Option A vs. Option B decision slides.

## Adapting the 6 Chapters to Any Domain

| Chapter | Product / Team Workflow | Backend / Security Protocol *(e.g. Auth Tokens)* | Data / Infra Runbook *(e.g. Zero-Downtime Migration)* |
|---|---|---|---|
| **1. Big Picture** | Actors, surfaces, automation triggers, outputs | Clients, API gateway, Auth service, DB + Redis revocation store | App `v1`/`v2` pods, Primary DB, backfill worker, cutover gates |
| **2. Contracts & Storage** | Real file/doc templates, DB tables, sample records | Cookie/JWT wire headers + `refresh_tokens` schema + Redis keys | Expand/Contract DDL snippets + column compatibility matrix |
| **3. Core Lifecycle** | Chronological happy-path walkthrough across key moments | Silent refresh sequence (`401 -> /refresh -> RT1→RT2 -> 200`) | 4-phase rollout timeline (Expand → Dual-Write → Cutover → Contract) |
| **4. Concurrency & Edge Cases** | Splits, interruptions, teammate dependencies | Concurrent multi-tab refresh within grace window | Long-running query lock queue (`NOT VALID` vs `ACCESS EXCLUSIVE`) |
| **5. Failure Modes & Recovery** | Retries, manual overrides, bad-guess recovery | Stolen token replay detection → family revocation → forced re-login | Point-of-no-return line + instant rollback matrix by phase |
| **6. Guardrails & Entrypoints** | Dry-run defaults, approval limits, CLI commands | `HttpOnly`/`SameSite`, SHA-256 hash-at-rest, fail-closed checks | `SET lock_timeout = '2s'`, batch size caps, verification SQL queries |

## Built-In Layout Primitives (`templates/overview.html`)

- **System maps & multi-actor layouts:** `.grid-2` / `.grid-3` with Level-1 `.stage-card` blocks directly on `--canvas` (zero nested bordered cards).
- **Schemas, RBAC matrices, compatibility tables:** `.tbl` with `tr.recessed` for unchanged rows and `tr.spot-g` / `tr.spot-r` for critical invariants.
- **Step-by-step protocol / rollout traces:** `.trace-list` + `.trace-row` (`.trace-green`, `.trace-amber`, `.trace-red`, `.recessed`).
- **Contract / config key-value summaries:** `.kv-list` + `.kv-row` (`.kv-key`, `.kv-val`) inside a single `.stage-card`.
- **Code shape & architecture diffs:** `.code-block` with `.diff-line` (`.diff-add`, `.diff-del`) for shallow file trees, component trees, call trees, or before/after refactor shapes when documenting codebases.
- **Interactive causal motion (strongly recommended on flow & failure chapters):** Pair a `▶ Play` button and clickable step chips with a moving token/record pill carrying a stable `view-transition-name` inside `SDT.transition()` so readers watch requests, tickets, or failures move across stations instead of reading static prose tables.
- **Plain-English mental model first:** Introduce unfamiliar concepts in everyday words first (e.g. *"10-minute Pass + one-time Replacement Ticket"*) before showing the underlying wire/DB names (`JWT`, `HttpOnly cookie`, `SHA-256`).

## Cold-Start Self-Check

- Could a non-specialist teammate understand **what happens and why** in 3 minutes — without googling acronyms or reading walls of static key-value boxes?
- Do at least the core flow and failure-mode chapters let the reader **play or trigger** a state change with smooth View Transitions?
- Are settled rules from `DECISIONS.md` (including `(chat)` policy rules) woven naturally into the chapters where they apply?
- Does `scripts/serve.py <session-dir>/overview.html --check` pass with **0 findings**, and does every chapter read cleanly at both full desktop (`1400×820`) and split-screen (`~720px`) widths?
