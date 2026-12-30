# Motion Spec (`MOTION.md`)

> **Principle:** One clear motion per story beat — carrying object permanence and spotlight transfer, never decoration. When the spotlight moves from Browser to Chat, a teammate changes roles, or a card glides columns, the exact same element moves smoothly at 60fps instead of replacing the screen with a brand-new layout.

Pair with [STORYBOARD.md](STORYBOARD.md) (`Message | Spotlight | Visual | Motion`).

## 1. Timing & Easing Tokens

- **Primary ease-out:** `cubic-bezier(0.22, 1, 0.36, 1)` (`--ease-out` — smooth deceleration, zero bounce/overshoot)
- **Micro-interaction:** `150ms` (button/chip hover, border highlights)
- **State / Magic-Move View Transition:** `280ms–360ms` (actors resizing/gliding between beats, cards moving columns, spotlight shifting)
- **Progress bar ramp:** `420ms` (completion bars climbing smoothly, e.g. `64% → 86%`)

## 2. Persistent Stage & Object Permanence (Native View Transitions API)

Never tear down the entire UI and render a completely unrelated screen on every beat. Keep **2–3 persistent actors** on stage with stable `view-transition-name` attributes (e.g., `actor-chat`, `actor-visual`, `actor-priya`) and wrap every beat or state change in `SDT.transition(fn)`:

```js
function transitionRender(fn) {
  if (document.startViewTransition && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.startViewTransition(fn);
  } else {
    fn();
  }
}
```

### Critical View Transition Rules

1. **One meaningful transition per beat:** Each step in `STORYBOARD.md` declares *one* motion (e.g. *"Chat glides left as vision opens right"*, *"Spotlight shifts to Chat while browser recedes"*, *"Priya glides from Paid Editor to Free Viewer"*).
2. **Unique `view-transition-name` across the entire live DOM:** Duplicate names in the same frame cause `document.startViewTransition()` to abort silently. On side-by-side Option A vs. Option B panels showing the same entity, prefix by panel: `a-card-312` vs. `b-card-312`.
3. **Pin sticky chrome out of root cross-fades:** Give sticky `.topbar` / `.feedback-dock` dedicated `view-transition-name` values (`sdt-chrome`, `sdt-dock`) with `animation: none` so navigation stays rock-steady.
4. **Key by stable entity ID, not array index:** Use `actor-priya` or `card-${c.id}` instead of array indices so items glide cleanly when reordered or moved.
5. **Animate progress bars cleanly:** Either update `.meter-fill.style.width` in place, or set the previous width first and advance inside `requestAnimationFrame`.

## 3. Accessibility & Hard Motion Bans

- Always honour `@media (prefers-reduced-motion: reduce)` — skip View Transitions in JS **and** disable pseudo-element transitions in CSS:
  ```css
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after,
    ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) {
      transition: none !important;
      animation: none !important;
    }
  }
  ```
- **Banned:** bouncy spring physics, decorative floating/pulsing loops, staggered slide-up fade-ins (`translateY`) on static slides or text boxes, and any transition that blocks clicking the next step.
