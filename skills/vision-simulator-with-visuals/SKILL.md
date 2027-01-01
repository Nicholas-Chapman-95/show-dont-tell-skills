---
name: vision-simulator-with-visuals
description: >-
  Turn a fuzzy product idea, project purpose, or "in an ideal world..." goal
  into a calm, playable HTML story simulator (vision.html) that starts with the
  user's intended outcome in use before simulating workflows, tools, or edge
  cases. Use when aligning on what a system is for and what success lets someone
  see or decide; skip for narrow single-fork trade-offs (use grill-with-visuals)
  or documenting an existing system (use alignment-overview-with-visuals).
---

# Vision Simulator With Visuals

**Goal:** Align on the **intended outcome first** by showing the **end result in use** (`01-vision/vision.html`) — what someone can now see or decide — so the user can say *"yes, that's the outcome I want"* or *"actually, that's not what we're building"* before simulating workflows, tools, or edge cases.

Resolve `references/`, `templates/`, and `scripts/` paths relative to this `SKILL.md`'s directory. Read [references/STORYBOARD.md](references/STORYBOARD.md), [references/DESIGN.md](references/DESIGN.md), [references/MOTION.md](references/MOTION.md), and [references/simulator-craft.md](references/simulator-craft.md) before authoring HTML.

---

## Core Rules

1. **Separate intended outcome from latest milestone and process — clarify before building if unclear.**
   - **Intended outcome:** What the finished system lets someone see, understand, or decide in use.
   - **Latest project milestone / handoff next action:** Where work left off — treat as context only, never as the goal.
   - **Process / workflow:** How individual items are created, classified, reviewed, or maintained.
   - **If the goal is unclear:** Pause before writing HTML. Briefly play back the intended decision in 2–3 lines of plain chat and ask what success would let the user do. Use any handoff doc as context; **never guess the goal from the next action**.
2. **Start `STORYBOARD.md` with the end result in use (before writing HTML).**
   - Open with **Step 1 · Set the scene** grounding **Situation**, **Stakes**, and **Intended Outcome** — and include **Options**, **Constraints**, or **Actors** *only* when contextually helpful (never a throwaway 1-liner, and never boilerplate boxes).
   - Make the **first visual scene (Step 2)** show the **end result in use**: what someone can now see or decide once this exists. Wait to explore workflow, tools, or edge cases until that outcome is right.
   - **Outcome-first check:** Ask yourself *"could someone agree with every screen here and still disagree about what we are building?"* If yes, pull back from the workflow and show the finished outcome first.
   - **Show the full decision frame, not only observed inputs:** For maps, baselines, coverage, or prioritization views, surface meaningful gaps even when observed requests or activity are zero so the user can see what is missing, not just what already showed up.
   - Plan 3–5 beats in a 4-column table: `Step | 1. Message | 2. Spotlight (1 Focus Only) | 3. Visual | 4. Motion`.
3. **Use Guided Progressive Reveal with crystal-clear commentary and keyboard arrows (`← / →`).**
   - Open directly on the **real artifact** (never block Step 1 with a text-only `Situation / Stakes / Goal` brief card), and reveal **one layer at a time** across 3–4 spacious steps (`Structure → Overlay Signal → Expose Gap → Interactive Decision`) so the screen never feels crowded.
   - Give every step **ultra-clear commentary**: a plain-English headline (`≤ 14 words`), 1 crisp sentence explaining what you are looking at, and a calm takeaway/question below the visual — always navigable via **`←` / `→` keyboard arrows** (with a quiet `← → keys` hint in the top bar).
   - Keep the visual language **quiet and unified** (`IBM Plex Sans` with `tabular-nums`, light `#FFFFFF` topbar + `#F8F9FA` canvas, 95% calm monochrome + strictly **one** restrained accent hue — zero 5-colour pastel fills, zero orange debug outlines, and zero monospace UI badge clutter).
4. **Be visually ambitious when the situation calls for it — match the artifact to the problem shape:**
   - **Spatial Map / Coverage Matrix** *(shared business map, coverage baseline, dependency graph)*: Full-width visual map or inline SVG diagram with proportional encodings and interactive lenses showing what someone can see or decide — including zero-activity blind spots.
   - **Live Product Surface** *(billing, RBAC, checkout, dashboard)*: Realistic interactive UI where controls mutate state directly.
   - **AI-Assisted / Team Workspace** *(planning partner, triage copilot)*: Outcome view + natural steering controls.
   - **Backend / Operational Lifecycle** *(token rotation, DB migration, failover)*: Playable trace or inline SVG timeline with fault/rollback triggers.
5. **One meaningful motion per beat + live interactivity.**
   - Keep persistent actors on stage with stable `view-transition-name` values so `SDT.transition()` glides cleanly between beats, plus at least 2 interactive clicks beyond `▶ Play` and `← / →`.
6. **Pass the 2-part quality gate before sharing.**
   - Start from `templates/vision.html`, run `scripts/serve.py <session-dir>/01-vision/vision.html --check` (`0` findings), **and visually inspect the rendered `1400×820` screenshot** to catch anything linters miss (SVG overlaps, wrapped footers, crowding, or unclear commentary).

---

## Session Flow

### 0. Confirm the Intended Outcome (When Unclear)

If the user's request is broad or accompanied by a handoff focused on a tactical next task:
- Use the handoff as background context, not as a substitute for the goal.
- In 2–3 lines of plain chat, play back the decision you think the system is meant to support and ask what success would let them see or do.
- Proceed to Step 1 once the intended outcome is clear (or if the user already stated it clearly).

### 1. Write `CONTEXT.md` & `00-scene/STORYBOARD.md`

Create `<session-dir>/CONTEXT.md` (`active: 01-vision/vision.html`) and `<session-dir>/00-scene/STORYBOARD.md` with the Scene Setup (`Situation · Problem / Stakes · Intended Outcome`) and 4-column Storyboard table opening on the **end result in use**.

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

### 3. Confirm the Outcome First, Then Iterate Live

First ask whether the **end result in use** is right before exploring workflow, tools, or edge cases:
*"Look at the opening outcome first — is this what you want to be able to see and decide? Once that's right, we can walk through how the workflow, tools, and edge cases should behave."*

Refine `00-scene/STORYBOARD.md` and `01-vision/vision.html` in place (auto-reloads via `/api/version`) until the outcome clicks.

### 4. Structured Handoff to Reality Grilling

Once approved, seed `<session-dir>/02-grill/DECISIONS.md` with:
- **What We Are Building:** 2–3 sentences summarizing the agreed outcome (what someone can now see or decide).
- **Shared Terms (Glossary):** any terms clarified.
- **Open Forks to Grill:** 3–5 concrete workflow, tool, or edge-case decisions to settle one at a time in **`grill-with-visuals`**.
