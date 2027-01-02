---
name: alignment-overview-with-visuals
description: >-
  Build an independent, cold-start visual system walkthrough (overview.html)
  explaining how an entire product, workflow, backend protocol, or migration
  works end-to-end — starting by setting the scene (Situation, Problem, Goal)
  and covering architecture, contracts, lifecycle, edge cases, and guardrails
  with settled DECISIONS.md rules woven in. Use for onboarding, walkthroughs,
  or wrapping up an alignment arc; use grill-with-visuals for open trade-offs.
---

# Alignment Overview With Visuals

**Goal:** Present one clear, standalone visual summary of the **agreed outcome and spec to execute against** (`03-overview/overview.html`) — written in plain human English so any teammate or coding agent can open it later without reading your chat history.

Resolve `references/`, `templates/`, and `scripts/` paths relative to this `SKILL.md`'s directory. Read [references/STORYBOARD.md](references/STORYBOARD.md), [references/DESIGN.md](references/DESIGN.md), [references/MOTION.md](references/MOTION.md), and [references/overview-choices.md](references/overview-choices.md) before authoring HTML.

---

## Core Rules

1. **Storyboard first + Scene Setup in Chapter 1.**
   - Write the chapter table (`Chapter | Message | Spotlight | Visual | Motion`) in `<session-dir>/STORYBOARD.md` before building `overview.html`.
   - **Chapter 1 (`Set the scene`)** must ground a cold-start reader in the **Situation**, **Problem**, **Goal**, and zoomed-out system map before showing schemas or lifecycles.
2. **Follow the shared studio system (`templates/overview.html`).**
   - Apply [references/STORYBOARD.md](references/STORYBOARD.md) and [references/DESIGN.md](references/DESIGN.md) for quiet typography, colour restraint, plain-English chapter commentary, and `← / →` keyboard navigation. Be visually ambitious where helpful (inline SVG system maps, interactive state matrices, animated flows) while keeping every screen uncluttered.
3. **Animate how the system moves — don't build 6 static tables.**
   - On lifecycle and failure-mode chapters, include an interactive `▶ Play` or state-change trigger wrapped in `SDT.transition()` with persistent actors (`view-transition-name`) so a cold-start reader literally watches requests, roles, or phases move.
4. **Domain-adaptive chapters (5–6 crisp chapters).**
   - **Ch 1 · Set the Scene & Big Picture:** Situation, Problem, Goal, actors, stores, and outputs.
   - **Ch 2 · Contracts & Storage:** Real schemas, file contracts, wire payloads, or entitlement matrices.
   - **Ch 3 · Core Lifecycle:** Happy-path walkthrough with persistent characters/IDs and smooth state transitions.
   - **Ch 4 · Edge Cases & Settled Rules:** Messy reality (downgrades, races, retries) with visual + `(chat)` rules from `DECISIONS.md` woven in.
   - **Ch 5 · Failure Modes & Guardrails:** Detection, recovery, safety limits, and operator commands.
5. **Solo mode without `DECISIONS.md`:** When documenting an existing repo/spec standalone, ground every chapter strictly in verified code/doc facts and list unverified assumptions on the final chapter.

---

## Workflow

### 1. Gather Context & Storyboard

- Read `<session-dir>/CONTEXT.md`, `00-scene/STORYBOARD.md`, `02-grill/DECISIONS.md`, and relevant codebase files.
- Plan 5–6 chapters in `00-scene/STORYBOARD.md` (with 1 Message, 1 Spotlight, 1 Visual, and 1 Motion per chapter).

### 2. Scaffold & Activate `03-overview/overview.html` on the Same Single Tab

- **Server already running from Vision/Grill:** scaffold and switch `/` to `03-overview/overview.html` automatically:
  ```bash
  python3 <this-skill-dir>/scripts/serve.py <session-dir> --init-only --activate --title "<System Name>"
  ```
- **Solo overview session (no server running yet):** start `serve.py` in the background:
  ```bash
  python3 <this-skill-dir>/scripts/serve.py <session-dir> --init --activate --title "<System Name>" --port 8765
  ```

Share **`http://127.0.0.1:8765/`** (the single live session URL).

### 3. Build, Gate-Check & Run Cold-Start Visual Review

- Keep every chapter `data-kind="locked"` with a short plain-English `data-title` and crystal-clear commentary navigable via `← / →` keyboard arrows.
- Run the 2-part quality gate from [references/DESIGN.md](references/DESIGN.md) (pass `--offline` in airgapped sandboxes):
  ```bash
  python3 <this-skill-dir>/scripts/serve.py <session-dir>/03-overview/overview.html --check
  ```
  Fix every finding until exit `0`.
- **Cold-start visual review (`1400×820` + split-screen `~720px`):** open `CONTEXT.md`, `02-grill/DECISIONS.md`, and `03-overview/overview.html` as a first-time reader — confirm zero visual overlaps, readable split-screen chapter wrapping, 100% offline `file://` rendering, and zero open ambiguities.
