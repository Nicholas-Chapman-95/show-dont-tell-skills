# Storyboard & Spotlight Guide (`STORYBOARD.md`)

> **Principle:** Sketch the story before writing HTML, speak like a human, and give the viewer **one clear place to look** on every step.

---

## 1. Sketch `00-scene/STORYBOARD.md` Before Writing HTML

Before creating or rewriting `vision.html`, `index.html`, or `overview.html`, write a short 4-column table in `<session-dir>/00-scene/STORYBOARD.md`:

| Step | 1. Message (One Point) | 2. Spotlight (Where to Look) | 3. Visual | 4. Motion |
|---|---|---|---|---|
| **1. Set the scene** | Plain-English context & intended outcome | Opening brief | Situation, stakes, and what success lets you decide | Target outcome enters Stage |
| **2. End result in use** | What someone can now see or decide | The target artifact or decision view | Finished outcome (before workflow, tools, or edge cases) | One smooth `SDT.transition()` move |
| **3. How it works (after outcome clicks)** | One plain-English workflow takeaway | The single highlighted step | Same layout, updated state | One smooth `SDT.transition()` move |

If you cannot name **one** spotlight and **one** clear move per step, the screen is doing too much — simplify it before writing HTML.

---

## 2. Start With the Intended Outcome (Never Cold Plunge, Never Guess From a Handoff)

Never drop a viewer cold into random fake rows or a throwaway 1-liner — **and** never blindly fill out a rigid 4-box template when parts of it don't help:

- **Always needed:** **Situation** (what we're looking at), **Stakes** (what breaks today), and **Intended Outcome** (what someone can see or decide when this exists).
- **Separate three things before storyboarding:**
  - **Intended outcome** — the end result in use and the decision it enables.
  - **Latest project milestone / handoff next action** — useful background context, *not* automatically the goal.
  - **Process / workflow** — how items are created, reviewed, or maintained to reach the outcome.
- **Show the end result in use first:** Before simulating review workflows, tools, or edge cases, show what someone can now see or decide and confirm that result is right. (If someone could agree with every screen and still disagree about what you are building, pull back to the outcome.)
- **Contextually helpful (include ONLY when it genuinely helps this step):**
  - **Options / Alternatives** — only when weighing approaches (skip when the reader already chose the approach and just wants to see how it works).
  - **Key pieces / people** — introduce only the 1–3 things the viewer will follow across steps.
  - **Hard constraints** — only when a real limit shapes the design.

---

## 3. Write Like a Human (Zero Robot Jargon)

In every user-facing title, label, and sentence inside HTML visuals:
- **Use everyday words** (*"saved in your project folder"*, *"simple question"*, *"summary & spec"*, *"anyone can open this later"*).
- **Never leak internal engineering or AI-methodology jargon** into user-facing copy (no *"on disk"*, *"ICM disk state"*, *"Walk Test"*, *"policy fork"*, *"cold-start handoff"*, or *"persistent actors"* inside visible UI text).
- **Never muddle two stories in one visual:** Keep an explainer of how a system works separate from a multi-step fictional example scenario.

---

## 4. The One-Spotlight Law (Clear Eye-Path)

1. **Strictly ONE spotlight on screen at a time.** Never put bright accent borders on both the left rail and the right stage.
   - **Left Story Rail:** Calm neutral styling (`#FFFFFF` + `1px solid var(--border)` active item, bold `#0F172A` text, muted `#475569` inactive items — zero orange borders).
   - **Right Stage:** The **single** focal card gets the `2px` accent/green border and elevation shadow.
2. **Top-aligned composition:** Keep the left rail and right stage aligned on the same top baseline (`align-items: start`) with clean spacing (`~40–44px`) so there are no awkward voids.
3. **Everything else stays quiet:** Secondary cards sit on flat `#E6EBF2` recessed surfaces with `#475569` text so your eye lands on the main point immediately.

---

## 5. Organized Session Folder & One Browser Tab

Behind the scenes, keep each session cleanly organized in numbered folders so anyone (or a fresh agent) can open the folder later and immediately understand the full picture without reading chat history:

```text
docs/visual-spec/<slug>/
├── CONTEXT.md                 # Index: current stage and active: <rel-path>
├── 00-scene/STORYBOARD.md     # Story plan written before HTML
├── 01-vision/vision.html      # 1. Happy-path mockup to align on the goal
├── 02-grill/
│   ├── DECISIONS.md           # Every detail agreed in chat or side-by-side visuals
│   ├── index.html             # 2. Side-by-side trade-off comparisons
│   └── feedback.json          # Browser notes
└── 03-overview/overview.html  # 3. Final visual summary + spec to build against
```

- **One live browser tab (`http://127.0.0.1:8765/`):** `serve.py` reads `active:` from `CONTEXT.md` and updates the user's single open tab automatically as you move from Vision → Grill → Summary.
- **Self-contained check:** Before finishing, verify that someone opening `CONTEXT.md`, `02-grill/DECISIONS.md`, and `03-overview/overview.html` with zero chat history gets the full picture in under a minute.
