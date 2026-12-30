# Visual Design System (`DESIGN.md`)

> **Direction:** Architectural Studio Light + One-Spotlight Hierarchy  
> Grounded in **One-Spotlight Focus**, **Figure–Ground Separation**, **Accessible Spotlight & Dim**, **Flat Non-Nested Containers**, and **Zero External UI-Framework Overhead** (100% standalone offline HTML, verified cleanly with rendered `impeccable detect`). Pair with [STORYBOARD.md](STORYBOARD.md) and [MOTION.md](MOTION.md).

---

## 1. The Six Non-Negotiable Visual Rules

1. **Subtract Everything Except the Point (Zero Chrome Bloat):**
   - **One visual = one point.** Before adding a bar, badge, kicker, or summary footer, ask *"does this directly show the difference?"* — if not, delete it.
   - **Max 1 status pill per option/group** (never stack topbar pills + slide rails + kicker banners + card badges + summary footers).
   - **Use one calm 2-zone shell:** Razor-thin dark topbar (`Title`, minimal controls) + quiet neutral left Story/Chapter Rail (when multi-step) + top-aligned spacious right Stage. Never put 4–5 competing chrome layers around a 2-second visual.
2. **The One-Spotlight Law (Clear Eye-Path):**
   - **Strictly ONE accent spotlight on screen at a time.** Never put bright accent borders on both the left rail and the right stage.
   - Keep navigation and story copy neutral (`#FFFFFF` + `1px solid var(--border)` active step); reserve the bold `2px` accent/semantic border + elevation shadow exclusively for the **single** focal object on stage.
   - Top-align multi-column layouts on the same baseline (`align-items: start`) so there are no awkward floating voids.
3. **Figure–Ground Separation & Accessible Receding (Zero WCAG Failures):**
   - Avoid warm beige/cream default canvases (`#FCFBF8`, `#EFECE6`) and low-contrast blush washes.
   - Use a crisp **cool slate canvas (`#F2F4F7`)**, a **deep slate-ink topbar (`#0F172A`)**, and pure **`#FFFFFF` surfaces** with clean `#CBD5E1` hairlines.
   - Never dim unchanged items with `opacity: 0.45` — recede them with a flat quiet surface (`#E6EBF2`), zero shadow, and WCAG-AA slate ink (`#475569`, `≥ 6:1` contrast).
4. **Zero Side-Tab Accent Borders (Anti-Slop Law):**
   - **NEVER put a thick colored stripe down one side of a rounded box** (`border-left: 4px solid ...` + `border-radius`).
   - Communicate state using a **full uniform `1.5px`–`2px` border**, a clean tinted surface, and a **leading solid status pill**.
5. **Zero Nested Cards (`1 + 1 = 3` Flat Hierarchy):**
   - Never put bordered rounded cards inside bordered rounded cards.
   - Use **one level of card elevation only**: frame A vs. B columns with a clean `1px` header hairline directly on `--canvas`, or use flat borderless tonal rows inside a single Level-1 card.
6. **Legibility Floors (`≥ 12px` UI, `≥ 13px` Body, `≤ 65ch` Measure):**
   - Display decision-settling numbers (`£310` vs. `£190`, `64% → 86%`) at **`26–32px` bold tabular monospace**.
   - **Hard typography floors:** all functional UI labels/badges `≥ 12px`; all body copy `≥ 13px` (ideally `14px`); prose line-length `≤ 65ch`; action buttons `white-space: nowrap`. Style `<input>::placeholder` with `color: var(--muted); opacity: 1;`.

---

## 2. Canonical Color Tokens (Shared Across All Templates)

Every starter template (`vision.html`, `deck.html`, `overview.html`) defines these exact CSS custom properties — always use these names directly:

| Token | Light (Default) | Dark (`html.dark`) | Role |
|---|---|---|---|
| `--canvas` | `#F2F4F7` | `#0B0F17` | Cool architectural slate canvas |
| `--surface` | `#FFFFFF` | `#131A26` | Primary elevated cards & active workspaces |
| `--recessed` | `#E6EBF2` | `#1A2333` | Flat recessed surface for unchanged background context |
| `--chrome` | `#0F172A` | `#06090F` | Slim high-contrast top navigation bar |
| `--ink` | `#0F172A` | `#F8FAFC` | Primary headlines & active titles |
| `--muted` | `#475569` | `#94A3B8` | Secondary labels, placeholders & recessed text (WCAG AA `≥ 6:1`) |
| `--border` / `--border-soft` | `#CBD5E1` / `#DCE3EC` | `#293548` / `#1F293A` | Crisp hairline borders & dividers |
| `--accent` / `--accent-bg` / `--accent-border` | `#C2410C` / `#FFF7ED` / `#EA580C` | `#F97316` / `rgba(249,115,22,0.14)` / `rgba(249,115,22,0.55)` | Single stage spotlight & primary interactive action |
| `--red` / `--red-bg` / `--red-border` | `#B91C1C` / `#FEF2F2` / `#EF4444` | `#F87171` / `rgba(248,113,113,0.14)` / `rgba(248,113,113,0.5)` | Blocked, error, revoked, or hidden mismatch |
| `--amber` / `--amber-bg` / `--amber-border` | `#B45309` / `#FFFBEB` / `#D97706` | `#FBBF24` / `rgba(251,191,36,0.14)` / `rgba(251,191,36,0.5)` | Bumped, displaced, warning, or waiting dependency |
| `--green` / `--green-bg` / `--green-border` | `#15803D` / `#ECFDF5` / `#16A34A` | `#4ADE80` / `rgba(74,222,128,0.14)` / `rgba(74,222,128,0.5)` | Recommended option, healthy state, or shipped win |
| `--accent-solid` / `--red-solid` / `--amber-solid` / `--green-solid` | `#C2410C` / `#B91C1C` / `#B45309` / `#15803D` | `#C2410C` / `#B91C1C` / `#B45309` / `#15803D` | Saturated badge/button fills pairing with `--on-solid: #FFFFFF` (WCAG AA `≥ 4.6:1`) |
| `--user-bubble-bg` / `--user-bubble-ink` | `#0F172A` / `#FFFFFF` | `#1E293B` / `#F8FAFC` | User message / prompt bubbles |

---

## 3. Typography & Zero-Dependency Primitive Kit

- **Studio Type Pair (Never AI-default `Inter` / `Roboto`):**
  Load **`IBM Plex Sans`** (`400;500;600;700`) + **`IBM Plex Mono`** (`500;600;700`) via Google Fonts (`display=swap`), with clean system fallbacks so offline `file://` opens stay sharp. Use `font-variant-numeric: tabular-nums` on all metrics, timestamps, and counters.
- **No external CSS/JS frameworks required:** Starter templates inline the canonical tokens, a clean CSS reset, `:focus-visible` outlines, styled inline `<code>`, and reusable real-surface CSS primitives — **zero remote JS** and **100% standalone offline HTML**.

### Built-In Primitive Classes (Ready in `vision.html`, `deck.html`, `overview.html`)

| Surface / Layout | Classes |
|---|---|
| **Calm 2-Zone Story Shell** | `.shell`, `.story-rail`, `.story-item` (+ `.active`), `.stage`, `.actor` (+ `.spotlight` / `.spotlight-green` / `.recessed`) |
| **Scene Setup Brief** | `.brief-rows`, `.brief-row` (+ `.brief-problem`), `.options-grid`, `.opt-tile` (+ `.opt-chosen`) |
| **Shared Starting State** | `.shared-strip` (single compact strip placed once above `.compare-grid`) |
| **A vs. B Columns** | `.compare-grid`, `.opt-col` (+ `.recommended`), `.opt-head`, `.opt-id`, `.letter`, `.opt-name`, `.opt-sub`, `.opt-body`, `.opt-foot` |
| **Status & Verdict Pills** | `.badge`, `.badge-red`, `.badge-amber`, `.badge-green`, `.badge-neutral`, `.badge-accent` |
| **Spotlight & Recede** | `.recessed`, `.spot`, `.spot-red`, `.spot-amber`, `.spot-green`, `.spot-accent`, `.spot-top`, `.spot-tag` |
| **Kanban / Queue Board** | `.board`, `.kcol`, `.kcol-head`, `.kcard` (+ `.spot .spot-*`), `.kcard-title`, `.kcard-meta` |
| **Metric Hero & Table** | `.metric-hero` (+ `.hero-red` / `.hero-green`), `.big-num`, `.big-sub`, `.tbl` (`tr.recessed`, `tr.spot-r`, `tr.spot-g`, `.num`) |
| **Slack / Chat Thread** | `.slack-list`, `.smsg` (+ `.smsg-red` / `.smsg-green` / `.smsg-quiet`), `.smsg-sub`, `.sthread` |
| **Backend Trace / Timeline** | `.trace-list`, `.trace-row` (+ `.trace-red` / `.trace-amber` / `.trace-green` / `.recessed`), `.trace-time`, `.trace-actor`, `.trace-msg` |
| **Overview Grid / Contracts** | `.stage-card`, `.grid-2`, `.grid-3`, `.kv-list`, `.kv-row` |

---

## 4. Hard Anti-Slop Quality Gate

Before presenting any HTML visual to the user, run the mandatory gate and verify `0` findings alongside a visual Squint Test at `1400×820`:

```bash
python3 <skill-dir>/scripts/serve.py <path-to-html-or-dir> --check
```

- Runs hardened static checks **plus** rendered `impeccable detect --viewport 1400x820` on `file://` URLs (pass `--offline` in airgapped sandboxes).
- **Zero competing spotlights**, **zero side-tab accent borders**, **zero nested cards**, **zero cream/beige reflex backgrounds**, **zero `Inter` / `Roboto` defaults**, **zero undersized text (`< 12px`)**, **zero WCAG AA contrast failures**, **zero emoji as UI icons**, and **zero raw markdown backticks** in visible HTML.
