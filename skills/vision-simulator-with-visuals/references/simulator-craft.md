# Simulator Craft: Building Calm, Playable Vision Stories

A vision is an **observable story that starts with the intended outcome in use**, not a cluttered dashboard, a 2×2 grid of text cards, or a premature simulation of a tactical workflow. Every `vision.html` starts from `STORYBOARD.md` (written before HTML) and uses the calm 2-zone shell (`Quiet Left Story Rail` + `Top-Aligned Single-Spotlight Stage`).

## Pick the Archetype That Fits the Domain

| Archetype | Opening Stage (After Step 1: Set the Scene) | Interactive Controls | Example |
|---|---|---|---|
| **1. Outcome / Decision View** | The finished map, baseline, or decision surface in use — showing what someone can now see or decide, including meaningful gaps with zero observed activity | Lens/filter toggles (`All needs`, `Uncovered gaps`, `Zero requests`), inspect item | Business capability map & coverage baseline |
| **2. Product / Workflow UI** | The target product outcome screen with 1–2 persistent actors (no invented chat sidebar) | Persona switcher, plan toggle, `+ Invite` / permission trigger | SaaS seat limits & RBAC |
| **3. AI-Assisted / Team Workspace** | Persistent `Chat` + `Live Workspace` gliding side by side | Natural steering chips + direct card/status manipulation | Weekly planning partner |
| **4. Backend / Operational Lifecycle** | Live trace + store state + user impact using 1–2 tracked requests/tokens | Fault & rollback triggers (`Replay stolen token`, `Trigger rollback`) | Auth token rotation or DB migration |

## What Makes a Vision Story Click

| Pattern | Good (`vision.html`) | Avoid (Cluttered Slop or Wrong Abstraction) |
|---|---|---|
| **Step 1 (`Set the scene`)** | Grounded **Situation**, **Stakes**, and **Intended Outcome** (distinct from the latest milestone or workflow) plus *only* what helps here | Dropping cold into fake rows, copying the next task from a handoff as the goal, or forcing boilerplate Option boxes |
| **Step 2 (`End result in use`)** | Shows what someone can now see or decide — including gaps that have zero observed requests/activity — before exploring workflow, tools, or edge cases | Simulating a polished 4-step review workflow where the user can agree with every screen and still disagree on what you are building |
| **Spotlight** | Strictly **ONE** accent border/shadow on stage; neutral left Story Rail | Orange borders on both the left rail and right stage fighting for attention |
| **Continuity & motion** | Same 2–3 persistent actors gliding via `SDT.transition()` + `view-transition-name` | Replacing the entire DOM layout on every click with random new screens |
| **Cast size** | 1 named character (e.g. `Priya Patel`) or 1–3 tracked domain items across every step | 6 filler teammate rows nobody reads |

## Quick Self-Check Before Sharing `vision.html`

- Did you separate the **intended outcome** from the latest handoff milestone and the process for getting there (and clarify in chat if the goal was unclear)?
- Does the first visual scene show the **end result in use** (what someone can see or decide) before workflow, tools, or edge cases — passing the *"could we agree on every screen and still disagree about what we're building?"* test?
- If the outcome is a map, baseline, or coverage view, can the user spot a meaningful gap even when there are zero observed requests for it?
- Did you write `STORYBOARD.md` (`Scene Setup` + `Message | Spotlight | Visual | Motion`) first?
- Did `python3 <this-skill-dir>/scripts/serve.py <session-dir>/01-vision/vision.html --check` exit `0`?
- Is there **strictly ONE spotlight** on screen per step, with zero competing borders or wrapped buttons?
- Does the entire composition sit cleanly above the fold at `1400×820`?
