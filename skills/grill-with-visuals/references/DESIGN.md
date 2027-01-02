# Visual Design System (`DESIGN.md`)

> **Direction:** Quiet Studio Monochrome + One Restrained Signal + Ambitious Domain Visuals  
> Restrained typography and colour are what let **ambitious, domain-native visuals** (interactive SVG relationship maps, proportional matrices, live UI surfaces, animated traces) look like studio craft instead of noisy AI slop. Pair with [STORYBOARD.md](STORYBOARD.md) and [MOTION.md](MOTION.md).

---

## 1. The Six Non-Negotiable Visual Rules

1. **One Primary Typeface (`IBM Plex Sans` + `tabular-nums`):**
   - Use **`IBM Plex Sans`** for 98% of the screen (headlines, commentary, labels, buttons, numbers with `font-variant-numeric: tabular-nums`).
   - **Stop switching to monospace on everyday UI labels** (no monospace kickers, step counters, status tags, or card footers). Reserve `IBM Plex Mono` strictly for literal code, SQL, filenames, or CLI commands inside `<code>`.
2. **95% Calm Monochrome + Strictly ONE Restrained Accent:**
   - Use a **light, unified studio canvas**: crisp `#FFFFFF` top bar with a `1px` bottom hairline, airy `#F8F9FA` canvas, pure `#FFFFFF` lifted cards, quiet `#EFF1F4` receded surfaces, charcoal `#111318` ink, and `#525866` secondary ink (`≥ 6.5:1` WCAG AA contrast).
   - **Ban multi-colour rainbow layouts:** never paint cards with pink/yellow/blue/green pastel fills or shout with solid-colour pills on every box.
   - Reserve **one restrained signal accent** (`--accent: #b91c1c` for gaps/risks, or `#15803d` for a single recommended choice) as a small `7px` status dot, crisp hairline border, or focal number — everything else stays serene charcoal monochrome.
   - **Embedded Real-Product Surfaces (`.product-surface`):** Keep the outer studio frame, top bar, commentary, diagrams, and comparison headers in Quiet Studio Monochrome. When simulating or comparing UI inside an existing product from the repo, an embedded `.product-surface` frame in `vision.html` or `deck.html` may mirror that product's real palette, spacing, and components (using real labels/data) — while still passing `--check` legibility and anti-slop guardrails (no banned fonts, `>= 12px` text, no thick side-tabs).
3. **Guided Progressive Reveal + Ultra-Clear Commentary + Keyboard Arrows (`← →`):**
   - Never dump a crowded 12-card dashboard onto frame 1, and never block frame 1 with a text-only `Situation / Stakes / Goal` brief card.
   - Open directly on the **real artifact** and reveal **one layer per step** across 3–4 calm steps (`Structure → Overlay Signal → Expose Gap → Interactive Decision`).
   - Put **crystal-clear plain-English commentary** at the top of each step (1 bold headline + 1 crisp sentence, `≤ 64ch`) and a single calm takeaway/question below the visual.
   - Wire **`←` / `→` keyboard arrow navigation** on every multi-step visual and display a quiet `← →` hint next to the controls.
4. **Be Visually Ambitious Where the Situation Calls for It:**
   - Quiet colour and typography are *not* an excuse for boring stacks of text boxes.
   - Reach for **domain-native visual forms** whenever the problem calls for them: **inline SVG** relationship maps/flows/timelines, proportional request/coverage bars, 2D matrices, interactive product canvases, state diagrams, and smooth `View Transitions` where elements glide and transform in place.
5. **Zero AI-Slop Tells (`0` Findings in `impeccable detect`):**
   - **Zero side-tab accent borders** (`border-left: 4px solid` on rounded boxes) and **zero orange debug outlines**.
   - **Zero nested cards** (one level of card elevation only; separate sections with whitespace and `1px` hairlines).
   - **Zero `opacity` dimming** on text (recede with `#EFF1F4` surface + `#525866` text so WCAG AA contrast always holds).
   - **Zero cream/beige reflex palettes**, **zero `Inter` / `Roboto`**, **zero emoji UI icons**, and **zero raw markdown backticks** in visible HTML.
6. **Legibility Floors (`≥ 12px` UI, `≥ 13.5px` Body, `≤ 65ch` Commentary):**
   - All functional UI text `≥ 12px` (prefer `13px`); body copy `14–15px`; decision-settling hero figures `26–32px` bold `tabular-nums`; buttons `white-space: nowrap`; `<input>::placeholder` styled at `color: var(--muted); opacity: 1;`.

---

## 2. Canonical Color Tokens (Shared Across All Templates)

Every starter template (`vision.html`, `deck.html`, `overview.html`) defines these exact CSS custom properties — always use these names directly:

| Token | Light (Default) | Dark (`html.dark`) | Role |
|---|---|---|---|
| `--canvas` | `#F8F9FA` | `#0D0F12` | Airy quiet studio canvas |
| `--surface` | `#FFFFFF` | `#15181E` | Primary lifted surfaces & light top bar |
| `--recessed` | `#EFF1F4` | `#1C2028` | Flat receded surface for inactive/background context |
| `--chrome` | `#111318` | `#F3F4F6` | Solid ink control fill (active tab, primary button) |
| `--ink` | `#111318` | `#F3F4F6` | Primary headlines, active text & focus borders |
| `--muted` | `#525866` | `#9CA3AF` | Secondary commentary, metadata & receded text (WCAG AA `≥ 6.5:1`) |
| `--border` / `--border-soft` | `#E2E5EA` / `#ECEEF2` | `#272C36` / `#1F242D` | Quiet hairlines & section rules |
| `--accent` / `--accent-bg` / `--accent-border` | `#B91C1C` / `#FEF2F2` / `#DC2626` | `#F87171` / `rgba(248,113,113,0.12)` / `rgba(248,113,113,0.5)` | Single restrained focal signal (gaps, blind spots, critical state) |
| `--red` / `--red-bg` / `--red-border` | `#B91C1C` / `#FEF2F2` / `#DC2626` | `#F87171` / `rgba(248,113,113,0.12)` / `rgba(248,113,113,0.5)` | Blocked, error, or blind-spot signal |
| `--amber` / `--amber-bg` / `--amber-border` | `#B45309` / `#FFFBEB` / `#D97706` | `#FBBF24` / `rgba(251,191,36,0.12)` / `rgba(251,191,36,0.5)` | Partial coverage, waiting, or caution |
| `--green` / `--green-bg` / `--green-border` | `#15803D` / `#ECFDF5` / `#16A34A` | `#4ADE80` / `rgba(74,222,128,0.12)` / `rgba(74,222,128,0.5)` | Recommended option or confirmed healthy state |

---

## 3. Typography & Zero-Dependency Primitive Kit

- **Primary Font:** Load **`IBM Plex Sans`** (`400;500;600;700`) via Google Fonts (`display=swap`) with clean system sans fallbacks. Load `IBM Plex Mono` only if rendering code/SQL blocks.
- **100% Standalone Offline HTML:** Zero external CSS/JS frameworks required. Starter templates inline the canonical tokens, clean reset, `:focus-visible` rings, keyboard arrow handler (`← / →`), and View Transitions helper (`SDT.transition()`).

### Dynamic Visual Archetypes (Pick the Form That Fits the Problem)

| Problem Shape | Visual Form | Progressive Reveal |
|---|---|---|
| **Spatial / Structural** *(capability maps, coverage baselines, architectures, dependencies)* | **Full-width Map / Matrix + inline SVG connectors** | Map structure → Overlay demand/data → Expose silent gaps → Click to decide |
| **Experiential / UI** *(dashboards, editors, pricing/RBAC screens, workspaces)* | **Live Interactive Product Surface** | Core outcome screen → Trigger key action → Inspect state change |
| **Temporal / Lifecycle** *(auth rotation, weekly rhythm, downgrade, DB migration)* | **Playable Timeline / Trace (`▶ Play` + `← →`)** | Steady state → Trigger event → Fault / edge case → Recovery |
| **Decision / Trade-Off** *(A vs. B structural forks)* | **Flat Side-by-Side Comparison (`deck.html`)** | Shared starting strip once above → Quiet monochrome Option A vs. Option B |
| **Code / Architecture Shape** *(file trees, component trees, call trees, control flow)* | **Inline chat sketch / shape-matched `diff` first; `.code-block` + `.diff-add`/`.diff-del` in HTML only when side-by-side comparison is needed** | Show a `diff` when the surrounding shape exists; show the whole block when mostly new |

---

## 4. Two-Part Quality Gate (Automated + Visual Eyes)

Before presenting any HTML visual to the user:

1. **Automated anti-slop gate (`0` findings):**
   ```bash
   python3 <skill-dir>/scripts/serve.py <path-to-html-or-dir> --check
   ```
   *(Runs static checks + rendered `impeccable detect --viewport 1400x820` on `file://`; pass `--offline` in airgapped sandboxes.)*
2. **Visual self-inspection (`1400×820` + split-screen `~720px`):**
   Render or open the page and inspect it at both full desktop (`1400×820`) and split-screen width (`~720px`, when tiled beside an IDE or chat window) — catch anything automated linters miss (overlapping SVG labels, awkward line wraps, redundant repeated labels, crowded cards, crushed rows, or unclear commentary) before sharing the URL.
