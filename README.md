# show-dont-tell-skills

**Agent skills for aligning with AI through interactive visuals — instead of walls of text or generic box-and-arrow diagrams.**

![Comparison showing a 135-word text-only /grill-me question beside a 2-second side-by-side real-surface Kanban visual](assets/before-after-comparison.png)

---

## When to Use Text vs. Visual Alignment

Text-only `/grill-me` and chat interviews are fast, lightweight, and still the right choice for crisp policy, naming, or yes/no decisions — `show-dont-tell-skills` intentionally keeps those in 2 lines of plain chat.

Visuals earn their keep when **structure, state transitions, or real surfaces** are involved, where two people (or you and an AI) can easily agree on the same words while picturing completely different systems:

| Situation | Best fit | Why |
|---|---|---|
| **Simple settings & yes/no questions** *(e.g. TTL 5m vs. 15m, auto-apply vs. ask first)* | **Plain text (`/grill-me` / 2-line chat)** | Faster to read and answer directly; wrapping two sentences in boxes adds noise |
| **Code structure, call trees, file layouts, or component diffs** | **Inline chat sketch / shape-matched `diff` (`grill-with-visuals`)** | Settles refactor forks in 2 seconds with zero HTML ceremony |
| **Aligning on how a product or workflow should feel** | **`vision-simulator-with-visuals`** | A playable `vision.html` simulator lets you click through the end state in 15 seconds instead of imagining bullet points |
| **Comparing structural or state trade-offs** *(boards, rows, threads, traces, locks)* | **`grill-with-visuals`** | Side-by-side real surfaces expose hidden mental-model bugs in 2 seconds without holding two paragraphs in your head |
| **Onboarding or signing off on a full system** | **`alignment-overview-with-visuals`** | Leaves an interactive, cold-start `overview.html` walkthrough alongside crisp `DECISIONS.md` |

---

## The 3-Step Flow & Skills

**`show-dont-tell-skills`** packages **four self-contained agent skills** under [`skills/`](skills/) (see [`skills/INDEX.md`](skills/INDEX.md)) to align with AI before writing code or tickets:

```text
1. Agree on the Goal     ──▶  vision-simulator-with-visuals    (show the end result in use so you can say "yes" or "not quite")
2. Iron Out the Details  ──▶  grill-with-visuals               (grill edge cases: side-by-side visuals or 2-line chat)
3. Share the Spec        ──▶  alignment-overview-with-visuals  (clear summary of the outcome + spec to build against)
```

| Skill | Job | Output |
|---|---|---|
| **[`ai-alignment-with-visuals`](skills/ai-alignment-with-visuals/SKILL.md)** | **Coordinator** — walks through Goal → Details → Spec on one live browser tab | Full alignment folder |
| **[`vision-simulator-with-visuals`](skills/vision-simulator-with-visuals/SKILL.md)** | **1 · Agree on the Goal** — confirm the intended outcome and show the end result in use before simulating workflows or edge cases | `01-vision/vision.html` |
| **[`grill-with-visuals`](skills/grill-with-visuals/SKILL.md)** | **2 · Iron Out the Details** — settle execution trade-offs one at a time via side-by-side visuals or 2-line chat | `02-grill/{index.html, DECISIONS.md}` |
| **[`alignment-overview-with-visuals`](skills/alignment-overview-with-visuals/SKILL.md)** | **3 · Share the Spec** — standalone visual summary of the agreed outcome and spec to execute against | `03-overview/overview.html` |

---

## Included Interactive Examples

### 0. How the 4 Skills Work Together (`examples/how-it-works/index.html`)
A plain-English 5-step interactive explainer of the workflow itself — showing how your **Chat**, **One Browser Tab (`localhost:8765/`)**, and **Project Folder** work together across Goal → Quick Chat → Side-by-Side Trade-Offs → Final Spec, with smooth View Transitions:

![Interactive How It Works explainer showing the 3-step visual alignment flow](assets/how-it-works-preview.png)

### 1. Outcome-First Capability & Coverage Map (`examples/capability-map-demo/index.html`)
A quiet, guided 4-step walkthrough (`← →` keyboard arrows or `▶ Play`) showing what a business does first, overlaying 30-day requests, exposing critical zero-request blind spots, and letting you click to scope Q1 coverage:

![Outcome-first Analytics Coverage Map showing 3 silent zero-request blind spots revealed in a quiet monochrome visual language](assets/capability-map-preview.png)

### 2. Playable Vision Simulator (`examples/vision-simulator-demo/vision.html`)
Experience how an outcome-first AI planning partner feels before debating scripts or databases — with `▶ Play week`, live steering chips, animated milestone progress, teammate dependencies, and a clickable Sprint Board using native View Transitions:

![Playable outcome-first Vision Simulator showing objectives, milestone progress, teammate dependencies, and plain-English steering](assets/vision-simulator-preview.png)

### 3. Side-by-Side Real-Surface Grill (`examples/grill-with-visuals-demo/index.html`)
Three clean real-surface decisions — an interactive Kanban WIP cap (with View Transitions card gliding), concrete before/after revenue rows (`£310` vs. `£190`), and a Slack `#deployments` thread mockup:

![Side-by-side Kanban decision comparison in grill-with-visuals](assets/grill-with-visuals-preview.png)

### 4. Cold-Start Product System Walkthrough (`examples/alignment-overview-demo/overview.html`)
A 6-chapter interactive walkthrough of **Team Seats, Upgrades & Roles** — covering Free vs. Team plans, a live click-to-cycle Seat Counter, playable 6th-member upgrade with proration, live `Owner / Editor / Viewer` workspace preview, animated `8 → 5` downgrade (converting excess seats to Free Viewers with zero deleted work), and billing guardrails:

![Interactive product system overview showing 8 paid Editors smoothly stepping down to 5 Paid Seats and 3 Free Read-Only Viewers on downgrade with zero data lost](assets/alignment-overview-preview.png)

---

## Quick Start

### 1. Install the skills

Every skill directory is self-contained (zero escaping `../` links), so you can install all four or any single skill cleanly:

```bash
# Recommended: install via skills CLI (works across Claude Code, Codex, Cursor, Antigravity)
npx skills add Nicholas-Chapman-95/show-dont-tell-skills

# Or install a single skill standalone
npx skills add Nicholas-Chapman-95/show-dont-tell-skills --skill grill-with-visuals
```

Or clone and symlink manually into `~/.agents/skills/` (or `.agents/skills/`):

```bash
git clone https://github.com/Nicholas-Chapman-95/show-dont-tell-skills.git
cd show-dont-tell-skills

for s in ai-alignment-with-visuals vision-simulator-with-visuals grill-with-visuals alignment-overview-with-visuals; do
  ln -sfn "$(pwd)/skills/$s" ~/.agents/skills/$s
done
```

### 2. Start a session with your agent

- **Full alignment arc:** *"Use `ai-alignment-with-visuals` — I want to design our seat-upgrade and RBAC permissions experience..."*
- **Playable vision only:** *"Use `vision-simulator-with-visuals` to simulate how our auth token rotation and revocation flow should behave."*
- **Settle open forks only:** *"Use `grill-with-visuals` to help me decide our zero-downtime Postgres migration lock strategy."*
- **Cold-start walkthrough:** *"Use `alignment-overview-with-visuals` to build an end-to-end visual walkthrough of this repo/protocol."*

### 3. Preview the examples locally

Open any example directly in a browser (`file://`, 100% offline with zero external JS) or serve locally with Python 3:

```bash
# Interactive "How It Works" explainer
open examples/how-it-works/index.html              # or xdg-open on Linux

# Before vs. After comparison
open examples/before-after-comparison/index.html   # or xdg-open on Linux

# Playable Vision Simulator demo
python3 skills/vision-simulator-with-visuals/scripts/serve.py examples/vision-simulator-demo --port 8765

# 3-domain Side-by-Side Grill demo
python3 skills/grill-with-visuals/scripts/serve.py examples/grill-with-visuals-demo --port 8766

# Team Seats, Upgrades & Roles Overview demo
python3 skills/alignment-overview-with-visuals/scripts/serve.py examples/alignment-overview-demo --port 8767
```

---

## Visual System, Storyboard Contract & Anti-Slop Gate

All visual skills share synced copies of [`shared/STORYBOARD.md`](shared/STORYBOARD.md), [`shared/DESIGN.md`](shared/DESIGN.md), [`shared/MOTION.md`](shared/MOTION.md), and [`shared/serve.py`](shared/serve.py) (verified via `python3 scripts/sync_skills.py --check`):

1. **Outcome First, Storyboard First & Plain Human Language (`STORYBOARD.md`):** Separate the intended outcome from the latest milestone and workflow, sketch a short 4-column plan (`Message | Spotlight | Visual | Motion`) starting with the end result in use before writing HTML, and write in everyday human English (zero internal jargon in visuals).
2. **Quiet Studio Language & Ambitious Domain Visuals (`DESIGN.md`):** One primary font (`IBM Plex Sans` + `tabular-nums`), light `#FFFFFF` topbar + `#F8F9FA` canvas, 95% calm monochrome + strictly **one** restrained accent hue — with optional embedded `.product-surface` frames to mirror an existing app's real UI and split-screen (`~720px`) responsiveness so pages work tiled beside your IDE/chat. Every multi-step view includes crystal-clear commentary and `← / →` keyboard arrow navigation.
3. **One Browser Tab & Organized Session Folder (`CONTEXT.md` + `serve.py`):** Every session saves cleanly into numbered stage folders (`CONTEXT.md`, `00-scene/STORYBOARD.md`, `01-vision/vision.html`, `02-grill/{DECISIONS.md, index.html, feedback.json}`, `03-overview/overview.html`) so anyone can pick it up without reading chat history, while `serve.py` keeps one open tab (`http://127.0.0.1:8765/`) updated automatically.
4. **2-Part Quality Gate (`serve.py --check` + Visual Self-Inspection):** Runs hardened static checks plus **rendered** `impeccable detect --viewport 1400x820` on `file://` URLs (pass `--offline` in airgapped sandboxes), followed by inspecting the rendered `1400×820` screenshot for visual overlaps, crowding, or unclear commentary.
5. **Causal motion via View Transitions (`MOTION.md`):** Keep 1–3 persistent actors on stage with stable `view-transition-name` values so `SDT.transition()` moves one meaningful thing per beat instead of replacing the screen.
6. **Skip visuals for simple yes/no or setting questions:** Ask simple numbers/toggles in 2 lines of plain chat (browser untouched) and log them in `DECISIONS.md` as `(chat)`.

---

## Tests & Repository Layout

```bash
python3 scripts/sync_skills.py --check
python3 -m unittest discover -s tests -v
```

```text
show-dont-tell-skills/
├── shared/                                    # Single source of truth (synced into skills/)
│   ├── STORYBOARD.md                          # Storyboard-first, One-Spotlight Law & human copy rules
│   ├── DESIGN.md                              # Studio Slate tokens, Primitive Kit & anti-slop rules
│   ├── MOTION.md                              # View Transitions & reduced-motion spec
│   └── serve.py                               # One-tab CONTEXT.md server, feedback & 2-tier --check
├── scripts/
│   └── sync_skills.py                         # Vendors shared/ into each standalone skill (--write / --check)
├── assets/                                    # Retina preview screenshots
├── examples/
│   ├── how-it-works/index.html                # Plain-English 5-step explainer of the 4 skills
│   ├── before-after-comparison/index.html     # Text-only /grill-me vs. visual comparison
│   ├── vision-simulator-demo/vision.html      # Playable outcome-first Vision Simulator
│   ├── grill-with-visuals-demo/               # 3-domain interactive A/B demo + DECISIONS.md
│   └── alignment-overview-demo/overview.html  # 6-chapter Team Seats, Upgrades & Roles walkthrough
├── skills/
│   ├── INDEX.md                               # Map of all 4 skills and how they compose
│   ├── ai-alignment-with-visuals/             # Coordinator (Vision -> Grill -> Overview)
│   ├── vision-simulator-with-visuals/         # Playable simulator skill + templates/vision.html
│   ├── grill-with-visuals/                    # Decision grilling skill + templates/{deck.html, DECISIONS.md}
│   └── alignment-overview-with-visuals/       # Cold-start walkthrough skill + templates/overview.html
└── tests/
    └── test_skills.py                         # Sync, self-containment, server security, static & rendered checks
```

## License

[MIT](LICENSE)
