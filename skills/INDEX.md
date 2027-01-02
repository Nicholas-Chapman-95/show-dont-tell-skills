# Skills Index

Each skill in this folder is a flat, **100% self-contained** directory (`skills/<name>/SKILL.md` with vendored `references/` and `scripts/`) so any agent harness (`npx skills add`, Claude Code, Codex, Cursor, Antigravity) can install them individually or together with zero broken relative paths.

## Visual Alignment Skills

| Skill | Job | When to use it | Primary output |
|---|---|---|---|
| **[`ai-alignment-with-visuals`](ai-alignment-with-visuals/SKILL.md)** | **Coordinator** | Full 3-step alignment from fuzzy goal to build-ready spec on one browser tab | Orchestrates Goal → Details → Summary |
| **[`vision-simulator-with-visuals`](vision-simulator-with-visuals/SKILL.md)** | **1 · Agree on the Goal** | Confirm the intended outcome and show the end result in use before exploring workflows, tools, or edge cases | `01-vision/vision.html` |
| **[`grill-with-visuals`](grill-with-visuals/SKILL.md)** | **2 · Iron Out the Details** | Settle execution trade-offs one at a time via the 3-tier ladder (2-line chat, inline code-shape sketch/diff, or side-by-side HTML) | `02-grill/{index.html, DECISIONS.md}` |
| **[`alignment-overview-with-visuals`](alignment-overview-with-visuals/SKILL.md)** | **3 · Share the Spec** | Present one clear visual summary of the outcome and spec to build against | `03-overview/overview.html` |

## Shared Specs (Synced Across All Visual Skills)

All visual skills vendor synced copies from `shared/` (verified via `python3 scripts/sync_skills.py --check`):
- **[`STORYBOARD.md`](STORYBOARD.md)** — Sketch the story before HTML (`Message | Spotlight | Visual | Motion`), contextual scene setup, plain human language, One-Spotlight Law, and organized session folders.
- **[`DESIGN.md`](DESIGN.md)** — Quiet Studio Monochrome palette (`#F8F9FA` canvas, `#FFFFFF` cards & light top bar, `#EFF1F4` recessed surfaces, `#111318` ink, `#525866` muted text, `IBM Plex Sans` + `tabular-nums`), optional `.product-surface` real-app frames, split-screen ergonomics, zero external JS frameworks, and anti-slop guardrails.
- **[`MOTION.md`](MOTION.md)** — Native View Transitions API (`SDT.transition` + globally unique `view-transition-name`), persistent stage actors (1 clear motion per beat), and `prefers-reduced-motion` support.

## How They Connect (One Browser Tab: `http://127.0.0.1:8765/`)

```text
Fuzzy goal / feature idea
        │
        ▼
  Stage 0 · CONTEXT.md + 00-scene/STORYBOARD.md   (Scene Setup + Message | Spotlight | Visual | Motion)
        │
        ▼
  vision-simulator-with-visuals          ──▶  01-vision/vision.html
        │
        ▼  (or start here for narrow infra/bug forks)
  grill-with-visuals                     ──▶  02-grill/{index.html, DECISIONS.md, feedback.json}
  (1 fork at a time; simple numbers stay in 2-line chat)
        │
        ▼
  alignment-overview-with-visuals        ──▶  03-overview/overview.html
  (cold-start walkthrough passing the ICM Walk Test -> ready for tickets)
```
