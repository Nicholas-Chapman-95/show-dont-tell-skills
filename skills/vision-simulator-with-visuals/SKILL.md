---
name: vision-simulator-with-visuals
description: >-
  Turn a fuzzy product idea, workflow, or "in an ideal world..." goal into a
  calm, playable HTML story simulator (vision.html) so the user experiences
  the target end state before grilling edge cases or writing tickets. Use when
  aligning on how a workflow, product UI, or operational lifecycle should feel;
  skip for narrow single-fork trade-offs (use grill-with-visuals) or documenting
  an existing system (use alignment-overview-with-visuals).
---

# Vision Simulator With Visuals

**Goal:** Align on the **goal and happy path** by mocking up a clickable prototype (`01-vision/vision.html`) so the user can immediately say *"yes, that's it"* or *"actually, that's not how I envisioned it"* — before ironing out execution details.

Resolve `references/`, `templates/`, and `scripts/` paths relative to this `SKILL.md`'s directory. Read [references/STORYBOARD.md](references/STORYBOARD.md), [references/DESIGN.md](references/DESIGN.md), [references/MOTION.md](references/MOTION.md), and [references/simulator-craft.md](references/simulator-craft.md) before authoring HTML.

---

## Core Rules

1. **Write `STORYBOARD.md` before writing HTML.**
   - Open with **Step 1 · Set the scene** grounding the **Situation** and **Stakes (Problem or Goal)** — and include **Options**, **Constraints**, or **Actors** *only* when contextually helpful (never a throwaway 1-liner, and never boilerplate boxes).
   - Plan 3–5 beats in a 4-column table: `Step | 1. Message | 2. Spotlight (1 Focus Only) | 3. Visual | 4. Motion`.
2. **Use the calm 2-zone shell + One-Spotlight Law.**
   - Left = quiet neutral Story Rail (only the active step opens; zero orange border on the rail).
   - Right = top-aligned persistent Stage with **strictly ONE spotlight** per step and **1–3 persistent actors** (never filler lists of 6 fake names or 2×2 text cards).
3. **Pick the right playable archetype (do NOT force an AI chat sidebar everywhere):**
   - **Product / Workflow UI** *(billing, RBAC, checkout)*: Direct product controls across key moments.
   - **AI-Assisted / Team Workspace** *(planning partner, triage copilot)*: Outcome view + natural steering chips.
   - **Backend / Operational Lifecycle** *(token rotation, DB migration, failover)*: Playable trace + fault/rollback triggers.
4. **One meaningful motion per beat + live interactivity.**
   - Keep persistent actors on stage with stable `view-transition-name` values so `SDT.transition()` glides cleanly between beats, plus at least 2 interactive clicks beyond `▶ Play`.
5. **Pass the anti-slop gate with `0` findings.**
   - Start from `templates/vision.html` and verify with `scripts/serve.py <session-dir>/vision.html --check` before sharing.

---

## Session Flow

### 1. Write `CONTEXT.md` & `00-scene/STORYBOARD.md`

Create `<session-dir>/CONTEXT.md` (`active: 01-vision/vision.html`) and `<session-dir>/00-scene/STORYBOARD.md` with the real Scene Setup (`Situation · Problem · Goal · Options`) and 4-column Storyboard table.

### 2. Scaffold, Build, Verify & Serve on One URL

Initialize from the starter template and start `serve.py` in the background (use `--init-only --activate` if a server is already running):

```bash
python3 <this-skill-dir>/scripts/serve.py <session-dir> --init --activate --title "<Topic>" --port 8765
```

Build `<session-dir>/01-vision/vision.html` strictly from `00-scene/STORYBOARD.md`, run the mandatory quality gate (pass `--offline` in airgapped sandboxes):

```bash
python3 <this-skill-dir>/scripts/serve.py <session-dir>/01-vision/vision.html --check
```

Fix every finding until exit `0`, then share the single session URL: **`http://127.0.0.1:8765/`** (which automatically serves `01-vision/vision.html` via `CONTEXT.md`).

### 3. Iterate Live Until It Clicks

Ask: *"Play through the story and try the controls — does the scene make sense, is it clear where to look on each step, and does this feel like the target experience?"*

Refine `00-scene/STORYBOARD.md` and `01-vision/vision.html` in place (auto-reloads via `/api/version`) until approved.

### 4. Structured Handoff to Reality Grilling

Once approved, seed `<session-dir>/02-grill/DECISIONS.md` with:
- **What We Are Building:** 2–3 sentences summarizing the agreed vision.
- **Shared Terms (Glossary):** any terms clarified.
- **Open Forks to Grill:** 3–5 concrete edge cases to settle one at a time in **`grill-with-visuals`**.
