# Simulator Craft: Building Calm, Playable Vision Stories

A vision is an **observable story**, not a cluttered dashboard or a 2×2 grid of text cards. Every `vision.html` starts from `STORYBOARD.md` (written before HTML) and uses the calm 2-zone shell (`Quiet Left Story Rail` + `Top-Aligned Single-Spotlight Stage`).

## Pick the Archetype That Fits the Domain

| Archetype | Opening Stage (After Step 1: Set the Scene) | Interactive Controls | Example |
|---|---|---|---|
| **1. Product / Workflow UI** | The actual product screen with 1–2 persistent actors (no invented chat sidebar) | Persona switcher, plan toggle, `+ Invite` / permission trigger | SaaS seat limits & RBAC |
| **2. AI-Assisted / Team Workspace** | Persistent `Chat` + `Live Workspace` gliding side by side | Natural steering chips + direct card/status manipulation | Weekly planning partner |
| **3. Backend / Operational Lifecycle** | Live trace + store state + user impact using 1–2 tracked requests/tokens | Fault & rollback triggers (`Replay stolen token`, `Trigger rollback`) | Auth token rotation or DB migration |

## What Makes a Vision Story Click

| Pattern | Good (`vision.html`) | Avoid (Cluttered Slop) |
|---|---|---|
| **Step 1 (`Set the scene`)** | Grounded **Situation & Stakes** plus *only* what is contextually helpful (e.g. Options or persistent actors) | Dropping cold into fake rows, a throwaway 1-liner, or forced boilerplate Option boxes |
| **Spotlight** | Strictly **ONE** accent border/shadow on stage; neutral left Story Rail | Orange borders on both the left rail and right stage fighting for attention |
| **Continuity & motion** | Same 2–3 persistent actors gliding via `SDT.transition()` + `view-transition-name` | Replacing the entire DOM layout on every click with random new screens |
| **Cast size** | 1 named character (e.g. `Priya Patel`) tracked across every step | 6 filler teammate rows nobody reads |

## Quick Self-Check Before Sharing `vision.html`

- Did you write `STORYBOARD.md` (`Scene Setup` + `Message | Spotlight | Visual | Motion`) first?
- Did `python3 <this-skill-dir>/scripts/serve.py <session-dir>/vision.html --check` exit `0`?
- Is there **strictly ONE spotlight** on screen per step, with zero competing borders or wrapped buttons?
- Does the entire composition sit cleanly above the fold at `1400×820`?
