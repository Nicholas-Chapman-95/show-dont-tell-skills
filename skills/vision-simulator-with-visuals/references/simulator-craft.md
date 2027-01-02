# Simulator Craft: Guided Progressive Reveal on Ambitious Visuals

A vision is an **uncluttered, guided reveal of the intended outcome in use** — neither a crowded BI dashboard dumped all at once nor a rigid text-brief slideshow in an orange box. Every `vision.html` opens directly on the real artifact, pairs each step with **crystal-clear plain-English commentary**, supports **`← / →` keyboard arrow navigation**, and reveals one layer per beat.

## Pick the Archetype That Fits the Domain

| Archetype | Opening Stage (End Result in Use) | Interactive Controls | Example |
|---|---|---|---|
| **1. Spatial Map / Coverage Matrix** | A clean, spacious map or inline SVG relationship diagram showing what someone can see or decide — including meaningful gaps with zero observed activity | Guided layers (`Map → Demand → Blind spots → Scope`) + click-to-inspect & prioritize | Business capability & analytics coverage map |
| **2. Live Product Surface** | The target product outcome screen directly on canvas (no invented chat sidebar); wrap inside `.product-surface` to mirror an existing app's real UI tokens/components inside the quiet studio shell | Persona switcher, plan toggle, `+ Invite` / permission trigger | SaaS seat limits & RBAC |
| **3. AI-Assisted / Team Workspace** | Outcome view + calm steering surface | Natural steering controls + direct card/status manipulation | Weekly planning partner |
| **4. Backend / Operational Lifecycle** | Inline SVG timeline or live trace + store state + user impact | Fault & rollback triggers (`Replay stolen token`, `Trigger rollback`) | Auth token rotation or DB migration |

## What Makes a Vision Story Click

| Pattern | Good (`vision.html`) | Avoid (Crowded Dashboard or Rigid Slideshow) |
|---|---|---|
| **Opening frame (`End result in use`)** | Opens directly on the clean, spacious artifact (≤ 8 primary nodes) with a 1-sentence commentary header — no text-only `Situation / Stakes / Goal` card blocking the view | Dumping 12 dense tiles + 4 KPIs + a 3-section drawer on frame 1, or forcing a 4-step workflow review before confirming the goal |
| **Progressive reveal** | Builds one layer per step (`Map → Overlay requests → Expose blind spots → Decide scope`) on the exact same canvas | Replacing the entire DOM layout on every click or hiding the point behind dense paragraphs |
| **Visual language** | Quiet studio shell per `DESIGN.md` (with optional `.product-surface` for real app mockups) | 5-colour pastel fills, shouting solid pills, heavy black chrome slabs, or bouncing between Sans and Mono labels |
| **Ambitious visuals** | Inline SVG flows, proportional bars, heatmaps, interactive matrices, or live product surfaces kept crisp by monochrome restraint | Generic stacks of rounded text boxes |
| **Commentary & navigation** | Plain-English headline (`≤ 14 words`) + 1 crisp sentence + calm bottom takeaway, navigable via `← / →` keyboard arrows (`← → keys` hint visible) | Vague jargon, unlabeled arrows, or requiring mouse-only clicking |

## Quick Self-Check Before Sharing `vision.html`

- Did you separate the **intended outcome** from the latest handoff milestone and the process for getting there (and clarify in chat if the goal was unclear)?
- Does Step 1 open directly on the **end result in use** (passing *"could we agree on every screen and still disagree about what we're building?"*)?
- For maps or coverage baselines, can the user clearly see meaningful gaps even when there are zero observed requests for them?
- Do **`←` / `→` keyboard arrows** step smoothly through every beat with crystal-clear commentary?
- Did `python3 <this-skill-dir>/scripts/serve.py <session-dir>/01-vision/vision.html --check` exit `0`?
- Did you **visually inspect desktop (`1400×820`) and split-screen (`~720px`) views** for overlapping SVG labels, line wraps, crowding, or redundant copy?
