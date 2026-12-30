---
name: ai-alignment-with-visuals
description: >-
  End-to-end visual alignment coordinator. Use when starting a new feature,
  workflow, or architecture from an open goal and you want the full 3-step arc:
  mock up the happy path to align on the goal, grill the execution details one
  by one, and finish with a clear visual summary and spec to build against.
---

# AI Alignment With Visuals

**Goal:** Align with the user before writing code in **3 plain steps**:

1. **Agree on the goal (`vision-simulator-with-visuals`)** — Mock up a clickable happy path (`01-vision/vision.html`) so the user can immediately say *"yes, that's what I meant"* or *"actually, that's not how I pictured it."*
2. **Iron out the details (`grill-with-visuals`)** — Work through execution trade-offs and edge cases one at a time: simple numbers/yes-no questions stay in 2 lines of plain chat; visual or tricky trade-offs show up side by side (`02-grill/index.html`), with every answer logged in `02-grill/DECISIONS.md`.
3. **Present the summary + spec (`alignment-overview-with-visuals`)** — Wrap up with one clear, standalone visual walkthrough (`03-overview/overview.html`) of the agreed outcome and spec to execute against.

*(Verify all three sibling skills are installed; if any are missing, ask the user to install the bundle with `npx skills add Nicholas-Chapman-95/show-dont-tell-skills`.)*

---

## Where to Start

| What the user brings | What to run |
|---|---|
| **Fuzzy idea, new feature, or workflow** | **1. Vision** → **2. Grill** → **3. Overview** |
| **Clear goal, narrow technical/infra trade-offs** | Skip Vision → **2. Grill** → **3. Overview** |
| **Just 2–3 open trade-offs** | **2. Grill** solo |
| **Existing system to explain or document** | **3. Overview** solo |

---

## Behind the Scenes: Storyboard First, One Browser Tab, Clean Folder

Before writing any HTML, sketch `00-scene/STORYBOARD.md` (`Message | Spotlight | Visual | Motion`) and `CONTEXT.md` inside `docs/visual-spec/<slug>/`:

```text
docs/visual-spec/<slug>/
├── CONTEXT.md                 # Index: current stage and active: <rel-path>
├── 00-scene/STORYBOARD.md     # Short story plan written before HTML
├── 01-vision/vision.html      # 1. Clickable happy-path mockup
├── 02-grill/
│   ├── DECISIONS.md           # Every agreed detail (visual + chat)
│   ├── index.html             # 2. Side-by-side trade-offs
│   └── feedback.json          # Browser notes
└── 03-overview/overview.html  # 3. Final summary + spec to build against
```

- **One live browser tab (`http://127.0.0.1:8765/`):** Start `serve.py` once in the background and share **`http://127.0.0.1:8765/`**. When moving to the next step, run `--init-only --activate` so `CONTEXT.md` switches `/` automatically — never make the user juggle multiple tabs.
- **Plain human language:** Keep user-facing visuals completely free of internal jargon (no *"on disk"*, *"ICM"*, *"policy fork"*, or *"Walk Test"* in UI text).
- **Quality gate:** Run `scripts/serve.py <file> --check` (`0` findings) before sharing, and confirm someone with zero chat history can open the finished folder and understand the outcome and spec immediately.
