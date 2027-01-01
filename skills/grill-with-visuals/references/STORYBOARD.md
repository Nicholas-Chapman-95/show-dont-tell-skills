# Storyboard & Progressive Reveal Guide (`STORYBOARD.md`)

> **Principle:** Sketch the 3–4 guided beats before writing HTML, open directly on the real artifact, reveal one layer at a time, write crystal-clear plain-English commentary, and always support `← / →` keyboard navigation.

---

## 1. Sketch `00-scene/STORYBOARD.md` Before Writing HTML

Before creating `vision.html`, `index.html`, or `overview.html`, write a short 4-column plan in `<session-dir>/00-scene/STORYBOARD.md`:

| Step | 1. Commentary (Headline + 1 Clear Sentence) | 2. Focus (What Stands Out) | 3. Visual Layer Added | 4. Motion / Interaction |
|---|---|---|---|---|
| **1. End result / baseline** | Plain-English framing of the finished artifact | Whole structure (calm monochrome) | Core map, screen, or baseline state | Clean opening canvas |
| **2. Overlay reality** | What happens when real demand, inputs, or actions hit | The key signal | Overlay bars, flows, or state update | Smooth `SDT.transition()` on same stage |
| **3. Expose gap or decision** | Why the core insight or trade-off matters | 1–3 spotlighted items (rest recedes) | Highlighted gap + 1 takeaway line below | Recede noise, lift focal items |
| **4. Interactive control** | Let the user test or prioritize directly | Live feedback on click | Interactive toggle / filter / decision | Direct click updates summary live |

If a step cannot state its **one clear takeaway** in a single plain-English sentence, simplify the visual before writing HTML.

---

## 2. Start With the Intended Outcome (Never Guess From a Handoff)

- **Separate three things before storyboarding:**
  1. **Intended outcome** — what the finished thing lets someone see, understand, or decide in use.
  2. **Latest project milestone / handoff next action** — useful background context, *not* automatically the goal.
  3. **Process / workflow** — how individual items are created, reviewed, or maintained.
- **Open on the end result in use:** Do not waste Step 1 on a text-only `Situation / Stakes / Goal` card. Put the 1-line framing in the crisp top commentary header and show the **real artifact** immediately so the user can react to what they will actually see and decide.
- **Show the full decision frame:** For maps, baselines, or coverage views, surface meaningful gaps even when observed requests or activity are zero so silent blind spots stay visible.

---

## 3. Crystal-Clear Commentary & Zero Robot Jargon

Every step must be effortlessly readable by a cold-start viewer stepping through with **`←` / `→` arrow keys**:
- **Headline (`≤ 14 words`):** States the single point of this step in plain English.
- **Subline (`1 sentence, ≤ 64ch`):** Explains *why* this matters or what changed on screen.
- **Bottom takeaway line:** States the concrete question to align on or the live impact of clicking.
- **Zero internal jargon:** Never leak internal skill/process terms into visible UI text (no *"on disk"*, *"ICM"*, *"Walk Test"*, *"policy fork"*, *"persistent actors"*, or *"cold-start handoff"*).

---

## 4. Quiet Monochrome + Guided Progressive Reveal

1. **Progressive disclosure beats dumping everything at once:** Keep each screen uncluttered (ideally `≤ 8` primary items on a map/board) and add data layers step by step (`Structure → Signal → Gap → Interactive Scope`) instead of showing every filter, KPI, and drawer on frame 1.
2. **Restrained colour lets ambitious visuals shine:** Stay 95% monochrome (`#FFFFFF` + `#F8F9FA` + `#EFF1F4` + `#111318`) with **one** restrained accent hue (`--accent`) reserved strictly for the focal insight — freeing you to build rich inline SVG flows, matrices, and live product surfaces without visual chaos.
3. **Keyboard arrows always work:** Every multi-step vision, grill deck, and overview binds `ArrowLeft` / `ArrowRight` and displays a quiet `← →` hint next to navigation controls.

---

## 5. Organized Session Folder & One Browser Tab

Keep each session cleanly organized in numbered folders so anyone (or a fresh agent) can open the folder later without reading chat history:

```text
docs/visual-spec/<slug>/
├── CONTEXT.md                 # Index: current stage and active: <rel-path>
├── 00-scene/STORYBOARD.md     # Short beat plan written before HTML
├── 01-vision/vision.html      # 1. Guided progressive-reveal vision
├── 02-grill/
│   ├── DECISIONS.md           # Every detail agreed in chat or side-by-side visuals
│   ├── index.html             # 2. Side-by-side trade-off comparisons
│   └── feedback.json          # Browser notes
└── 03-overview/overview.html  # 3. Final visual summary + spec to build against
```

- **One live browser tab (`http://127.0.0.1:8765/`):** `serve.py` reads `active:` from `CONTEXT.md` and updates the single open tab automatically as you move from Vision → Grill → Overview.
- **Self-contained check:** Before finishing, confirm someone opening `CONTEXT.md`, `02-grill/DECISIONS.md`, and `03-overview/overview.html` with zero chat history gets the full picture in under a minute.
