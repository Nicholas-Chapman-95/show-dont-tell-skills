---
name: ai-alignment-with-visuals
description: >-
  End-to-end visual alignment coordinator. Use when starting a new feature,
  workflow, or architecture from an open goal and you want the full 3-step arc:
  confirm the intended outcome and show the end result in use, grill the
  execution details one by one, and finish with a clear visual summary and spec
  to build against.
---

# AI Alignment With Visuals

**Goal:** Align with the user before writing code in **3 plain steps**:

1. **Agree on the goal (`vision-simulator-with-visuals`)** — Confirm the **intended outcome** first (distinct from the latest project milestone or workflow), then show the **end result in use** (`01-vision/vision.html`) so the user can say *"yes, that's what I want to see and decide"* before exploring how the work flows.
2. **Iron out the details (`grill-with-visuals`)** — Work through execution trade-offs, workflows, and edge cases one at a time using the 3-tier ladder: 2-line plain chat (`(chat)`) for numbers/yes-no, inline code-shape sketches or shape-matched `diff`s (`(chat-sketch)`) for code/refactor structure, or side-by-side HTML visuals (`02-grill/index.html`) for real surfaces, rows, and traces — all logged in `02-grill/DECISIONS.md`.
3. **Present the summary + spec (`alignment-overview-with-visuals`)** — Wrap up with one clear, standalone visual walkthrough (`03-overview/overview.html`) of the agreed outcome and spec to execute against.

*(Verify all three sibling skills are installed; if any are missing, ask the user to install the bundle with `npx skills add Nicholas-Chapman-95/show-dont-tell-skills`.)*

---

## Before Building Anything: Outcome vs. Milestone vs. Process

When a user asks to align on a project — especially alongside a repo, ticket, or handoff doc — explicitly separate three things before sketching a storyboard or building HTML:

1. **Intended outcome:** What the finished thing lets someone see, understand, or decide in use.
2. **Latest project milestone:** The next action or tactical task sitting in a handoff doc or backlog. Treat this as **context, not the goal**.
3. **Process / workflow:** How individual items are reviewed, classified, built, or maintained to get there.

**If the goal is unclear:** Pause before building a simulator. Briefly play back the intended decision in 2–3 lines of plain chat and ask what success would let the user see or decide. Never guess the goal from the next action in a handoff.

**Start the vision with the end result in use:** Have the first storyboard scene show what someone can now see or decide once the system exists, and ask whether that result is right **before** simulating review workflows, tools, or edge cases. *(Sanity check: if someone could agree with every screen and still disagree about what you are building, you zoomed into a workflow too early.)*

---

## Where to Start

| What the user brings | What to run |
|---|---|
| **Fuzzy idea, project purpose, or open goal** | **0. Clarify intended outcome** (if unclear) → **1. Vision** *(end result in use first)* → **2. Grill** → **3. Overview** |
| **Clear outcome, narrow technical/infra trade-offs** | Skip Vision → **2. Grill** → **3. Overview** |
| **Just 2–3 open trade-offs** | **2. Grill** solo |
| **Existing system to explain or document** | **3. Overview** solo |

---

## Behind the Scenes: Storyboard First, One Browser Tab, Clean Folder

Before writing any HTML, sketch `00-scene/STORYBOARD.md` (`Message | Spotlight | Visual | Motion`) and `CONTEXT.md` inside `docs/visual-spec/<slug>/`:

```text
docs/visual-spec/<slug>/
├── CONTEXT.md                 # Index: current stage and active: <rel-path>
├── 00-scene/STORYBOARD.md     # Short story plan written before HTML
├── 01-vision/vision.html      # 1. End result in use + clickable vision
├── 02-grill/
│   ├── DECISIONS.md           # Every agreed detail (visual + chat)
│   ├── index.html             # 2. Side-by-side trade-offs
│   └── feedback.json          # Browser notes
└── 03-overview/overview.html  # 3. Final summary + spec to build against
```

- **One live browser tab (`http://127.0.0.1:8765/`):** Start `serve.py` once in the background and share **`http://127.0.0.1:8765/`**. When moving to the next step, run `--init-only --activate` so `CONTEXT.md` switches `/` automatically — never make the user juggle multiple tabs.
- **Plain commentary & keyboard navigation:** Keep user-facing visuals completely free of internal jargon (no *"on disk"*, *"ICM"*, *"policy fork"*, or *"Walk Test"* in UI text), pair every step with crisp plain-English commentary, and support `← / →` keyboard arrows throughout.
- **2-part quality gate:** Follow `DESIGN.md` (`scripts/serve.py <file> --check` with `0` findings + visual inspection at `1400×820` and split-screen `~720px`), confirming someone with zero chat history can open the finished folder and understand the outcome and spec immediately.
