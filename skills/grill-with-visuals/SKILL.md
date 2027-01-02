---
name: grill-with-visuals
description: >-
  Interview the user and resolve ambiguities, trade-offs, or edge cases one
  decision at a time using uncluttered side-by-side real-surface HTML visuals
  (Kanban boards, sample rows, Slack threads, clickable UIs, backend traces,
  lock timelines) while maintaining a live deck (index.html) and DECISIONS.md.
  Skip visuals for simple scalar/boolean questions (ask in 2-line chat instead)
  and use vision-simulator-with-visuals first for open-ended goals.
---

# Grill With Visuals

**Goal:** Settle open ambiguities and trade-offs **one decision at a time** — using calm, side-by-side real-surface visuals when layout or state differs, and 2-line plain chat when it doesn't.

Resolve `references/`, `templates/`, and `scripts/` paths relative to this `SKILL.md`'s directory. Read [references/STORYBOARD.md](references/STORYBOARD.md), [references/DESIGN.md](references/DESIGN.md), [references/MOTION.md](references/MOTION.md), and [references/visual-choices.md](references/visual-choices.md) before authoring your first slide.

---

## Core Rules

1. **One decision at a time.** Never dump a multi-question form, and never bundle two choices into one A/B fork. Pick the single highest-leverage open fork from `DECISIONS.md`.
2. **3-Tier Visual Ladder (Smallest View That Settles the Fork):**
   - **Tier 1 · 2-line plain chat (`(chat)`):** Scalars, booleans, toggles, naming, or simple policy rules (*"5 free seats vs. 3?"*, *"TTL 5m vs. 15m?"*). Leave the browser untouched.
   - **Tier 2 · Inline chat code-shape sketch or shape-matched `diff` (`(chat-sketch)`):** Code, refactor, or architecture forks where the real surface is code structure — shallow file trees, call trees, component trees, pseudocode control flow, or short Mermaid sequences. Use a **shape-matched `diff`** when the surrounding structure already exists; show the **whole block** when most of it is new or omitted context would hide ownership or order. Leave the browser untouched.
   - **Tier 3 · Live side-by-side HTML slide (`#slide-id` in `02-grill/index.html`):** Real product/workflow surfaces, multi-row data changes, Kanban/Slack/UI mockups, lock queues, concurrent traces, or anything needing interactivity.
   - **Log all three tiers in `02-grill/DECISIONS.md`** as `(chat)`, `(chat-sketch)`, or `#slide-id`.
3. **Storyboard 1 row before adding each Tier 3 visual slide.**
   - Append one row (`Commentary | Focus | Visual | Motion`) to `<session-dir>/00-scene/STORYBOARD.md`, follow [references/STORYBOARD.md](references/STORYBOARD.md) and [references/DESIGN.md](references/DESIGN.md) for commentary, typography, quiet palette, keyboard navigation, and `.product-surface` framing, and reach for domain-native visuals over generic boxes.
4. **Reuse the same persistent actors from Vision.**
   - If coming from `vision-simulator-with-visuals`, keep the exact same scenario and characters (never invent unrelated examples mid-session). Fit every slide cleanly above the fold at `1400×820`.
5. **Zero insider jargon.** Use plain English in slide titles and labels; record term boundaries in `DECISIONS.md` with an explicit *"Does NOT Mean"* column.

---

## Session Flow

### 1. Scaffold & Activate `02-grill/index.html` on the Same Single Tab

- **No server running yet:** initialize and start `serve.py` in the background:
  ```bash
  python3 <this-skill-dir>/scripts/serve.py <session-dir> --init --activate --title "<Topic>" --port 8765
  ```
- **Server already running from Vision:** scaffold and switch `/` to `02-grill/index.html` automatically without starting a second server:
  ```bash
  python3 <this-skill-dir>/scripts/serve.py <session-dir> --init-only --activate --title "<Topic>"
  ```

The user keeps the **exact same single tab (`http://127.0.0.1:8765/`)** — `serve.py` sees `active: 02-grill/index.html` in `CONTEXT.md` and reloads it into the grill deck automatically.

### 2. Run the Grill Loop (Repeat Until Aligned)

For each open fork in `02-grill/DECISIONS.md`:

1. **Read browser feedback first.** Check `<session-dir>/02-grill/feedback.json` (`pages["index.html"].slides.<slideId>`). Address any unaddressed notes, then mark them addressed so you don't re-trigger next turn.
2. **Apply the 3-Tier Visual Ladder.**
   - **Tier 1 (number, toggle, yes/no):** ask in 2 lines of plain chat and log `(chat)` in `02-grill/DECISIONS.md`.
   - **Tier 2 (code/refactor/architecture structure):** sketch a shallow tree, call flow, component tree, or shape-matched `diff` inline in chat (see [references/visual-choices.md](references/visual-choices.md)), ask for the pick, and log `(chat-sketch)` in `02-grill/DECISIONS.md`.
   - **Tier 3 (real surface, rows, trace, or interactive UI):** proceed to step 3 below.
3. **Storyboard & verify visual slide.** Append 1 row to `00-scene/STORYBOARD.md`, add `<section class="slide" id="<slug>" data-kind="decision" data-title="...">` in `<session-dir>/02-grill/index.html`, and run the 2-part quality gate from [references/DESIGN.md](references/DESIGN.md) (pass `--offline` in airgapped sandboxes):
   ```bash
   python3 <this-skill-dir>/scripts/serve.py <session-dir>/02-grill/index.html --check
   ```
   Fix every finding until exit `0`, and inspect rendered `1400×820` + split-screen `~720px` views. Save — the browser auto-reloads in place.
4. **Ask one crisp question in chat (1–3 short sentences).** Point to the live visual and ask for their pick (or a note in the bottom bar).
5. **Lock in the answer.** Convert the slide to `data-kind="locked"`, log the decision in `02-grill/DECISIONS.md`, remove it from *Open Forks*, and move to the next fork.

### 3. Wrap Up

When zero open forks remain:
1. Remove any placeholder `kickoff` slide from `02-grill/index.html`.
2. Ensure `02-grill/DECISIONS.md` cleanly lists *What We Are Building*, *Shared Terms*, *Agreed Decisions* (`#slide-id` + `(chat-sketch)` + `(chat)`), and *Explicitly Out of Scope*.
3. Offer **`alignment-overview-with-visuals`** next to generate the cold-start `03-overview/overview.html`.

---

## Slide Authoring Rules (`<session-dir>/index.html`)

- Keep slide titles as plain-English questions (under ~14 words) and explanatory copy to 1–2 lines (`max-width: 64ch`).
- Use realistic names, IDs, and numbers — never `Item 1` or `User A`.
- Prefix `view-transition-name` per panel (`a-...` vs `b-...`) when animating Option A vs. Option B so names stay globally unique.
