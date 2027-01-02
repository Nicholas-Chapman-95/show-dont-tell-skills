# Choosing the Right Decision Visual

Match the visual to your **zoom level**:

- **Zoomed in (one rule, screen, query, trace, or lock):** Ask *"When this happens in real life, what does the human or operator actually look at?"* — draw **that real surface or concrete trace**.
- **Zoomed out (end-to-end process across people or services):** Show **Current vs. Proposed flow / swimlanes** with real actors, handoffs, and wait times — then zoom back in whenever a step gets fuzzy.

---

## Tier 2: Inline Chat Code-Shape Sketches & Shape-Matched `diff`s

For code, refactor, or architecture forks, skip HTML ceremony and reply inline in chat using the smallest shape that matches what is changing. Log settled picks as `(chat-sketch)` in `DECISIONS.md`.

- **File-layout `diff`** — when splitting, renaming, or reorganising modules:
  ```diff
   src/
   ├── commands/
  +│   └── show-me.ts       # expands the slash command
   ├── sessions/
  -└── transport.ts
  +└── transport/
  +    ├── client.ts
  +    └── stream.ts
  ```
- **Call-tree / control-flow `diff`** — when moving or inserting a step in a runtime path or handler:
  ```diff
   submitForm
     createSession
       persistPrompt
  +    expandSkillMention
       launchAgent
  -  navigateToSession
  +  navigateToSession
  +    subscribeToEvents
  ```
- **Component-tree `diff`** — when changing UI composition, state, or module boundaries:
  ```diff
   <SessionPage>
     useSessionEvents()
     <SessionToolbar>
  +    <RunSkillButton />
     <SessionTimeline>
  +    <SkillResultCard />
  ```
- **Whole-block rule:** Use a `diff` when the surrounding shape already exists. Show the **whole block** (shallow file tree, call tree, pseudocode, or short Mermaid sequence) when most of it is new or omitted context would hide ownership or order.

---

## Tier 3: Visual Archetypes by Domain (Using `templates/deck.html` Classes)

| If you are deciding on... | Show this | Recommended classes | Do NOT show this |
|---|---|---|---|
| **Workflow, prioritization, sprint, or triage rules** | The actual **board or queue** with WIP counters and realistic cards moving or blocking | `.board`, `.kcol`, `.kcard` + `.spot .spot-{red,amber,green}` | Generic `Backlog -> Review -> Done` boxes |
| **Data models, SQL/dbt transforms, or metric definitions** | **3–5 concrete sample input rows** transforming into output rows + headline metric | `.metric-hero`, `.big-num`, `.tbl` (`tr.recessed`, `tr.spot-r`, `tr.spot-g`) | Database cylinders and ETL arrows |
| **Bots, alerts, emails, or notifications** | **Mockup of the actual channel, thread, or inbox** at a real timestamp | `.slack-list`, `.smsg`, `.smsg-{red,green,quiet}`, `.sthread` | `Event -> Formatter -> Slack` boxes |
| **Backend protocols, auth, retries, queues, or concurrency races** | **Timestamped multi-actor trace** (`10:15:00.012 Tab A -> POST /refresh`) paired with **store row + user impact** | `.trace-list`, `.trace-row` (+ `.trace-{red,amber,green}`), `.tbl` | Boxes labeled "Auth Service" and "Client" |
| **Database migrations, lock queues, or rolling-deploy compatibility** | **Lock/query queue timeline** (`15s analytics SELECT` → `ACCESS EXCLUSIVE` blocking 1,200 QPS vs. `NOT VALID`) or **mixed `v1 + v2` pod read/write compatibility matrix** | `.trace-list`, `.tbl`, `.badge-{red,amber,green}` | Abstract "Expand → Contract" boxes without locks or pod versions |
| **Web/app UI features, pricing tiers, or RBAC permissions** | **Clickable mini-mockup** of the actual screen, modal, or permission matrix with realistic roles (wrap inside `.product-surface` to mirror an existing app's real UI tokens/components inside the quiet studio shell) | `.product-surface`, `.stage-card`, `.tbl`, interactive buttons calling `SDT.transition()` | Bulleted lists describing button placements |
| **Code architecture, module layout, or component boundaries *(when side-by-side HTML is warranted)*** | Use **Tier 2 inline chat** first; escalate to HTML only when comparing dense before/after shapes side by side | `.code-block`, `.diff-line`, `.diff-add`, `.diff-del` | Prose paragraphs describing folder moves |
| **Timing, scheduling, or state transitions** | Aligned **time snapshots** (`09:20` → `10:00` → `10:20`) or a concrete record walking through states with forbidden edges blocked | `.grid-3`, `.stage-card`, `.trace-list` | Dense UML bubbles or prose stacks |

---

## Rules for Option A vs. Option B Slides

1. **Always side-by-side (`class="compare-grid"`).** Put Option A and Option B in two `.opt-col` columns directly on `--canvas` (mark the recommendation `.opt-col.recommended`). Never bundle two separate actions into one A/B fork.
2. **Put shared context once in `.shared-strip`.** Hold the starting scenario constant (same ticket, same order `#1042`, same stolen token `RT1`) above `.compare-grid` so A and B show *only* what differs.
3. **Spotlight only what changed.** Follow [DESIGN.md](DESIGN.md) & [MOTION.md](MOTION.md): recede unchanged items with `.recessed`, spotlight changes with `.spot .spot-{red,amber,green}` and `.badge-*`, and fit cleanly above the fold at `1400×820`.
4. **Use the 3-tier ladder — skip HTML when chat is sharper.** For simple numbers, toggles, or yes/no rules (*"TTL 5m vs 15m?"*), ask in 2 lines of plain chat and log `(chat)` in `DECISIONS.md`. For code/module/call-tree structure forks, sketch inline with a shape-matched `diff` or whole block and log `(chat-sketch)` in `DECISIONS.md`.
5. **Keep per-slide interactivity isolated.** If a slide has interactive toggles, scope selectors to `#<slide-id>` and prefix `view-transition-name` per panel (`a-...` vs `b-...`).
