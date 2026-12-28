# Gotchas and Reference Tables

High-signal content: pitfalls experts learn the hard way + lookup tables you'll reach for mid-build. This file assumes you already know SVG basics — if you don't, read `fundamentals.md` first.

**Always relevant**, regardless of task size. Read this before shipping.

---

## The transform-order trap

`transform="translate(100, 50) rotate(45) scale(2)"` does NOT apply left-to-right.

SVG applies transforms **right-to-left**: scale first, then rotate, then translate. The rendered result is the same as nesting groups outside-in:

```xml
<!-- These two are equivalent -->
<g transform="translate(100, 50) rotate(45) scale(2)"><circle/></g>

<g transform="translate(100, 50)">
  <g transform="rotate(45)">
    <g transform="scale(2)">
      <circle/>
    </g>
  </g>
</g>
```

**Why this matters:** if you want to rotate around a specific point, the naive `translate → rotate → translate-back` sequence fails when written right-to-left. Use `rotate(angle, cx, cy)` instead, or reason about transforms as stacked parent groups.

---

## `opacity` creates a stacking context that fights filters

This is one of the most load-bearing gotchas in SVG. Setting `opacity` on a filtered group (or the filtered element itself) can cause the filter to render incorrectly — halos clipped, glows doubled, blend modes wrong.

**Never do this:**
```xml
<g opacity="0.6" filter="url(#neonGlow)">...</g>  <!-- filter breaks -->
```

**Instead:**
```xml
<g filter="url(#neonGlow)">
  <text fill-opacity="0.6">...</text>  <!-- per-channel opacity, filter stays intact -->
</g>
```

Rules:
- **Per-channel opacity** (`fill-opacity`, `stroke-opacity`) — safe with filters.
- **Element `opacity`** — creates a new stacking context. Applies AFTER the filter, doubling up effects.
- **Animating `opacity`** on a filtered group often jitters in Safari — animate the inner element's `fill-opacity` instead.

---

## Default `fill` is black, not inherited

If you omit `fill` on a child, it does NOT inherit from the parent `<g>` unless the parent set `fill` explicitly. Missing fill → the element renders **black**. On a dark background, that means invisible.

```xml
<g>
  <text>invisible on dark</text>  <!-- defaults to fill="#000" -->
</g>
```

Fix: set `fill` on every `<text>` element, or set it on the enclosing `<g>` so children inherit.

---

## Filter region is the silent killer

Default filter region is `x="-10%" y="-10%" width="120%" height="120%"`. Any blur larger than ~2px gets clipped.

| `stdDeviation` | Minimum region |
|---|---|
| 1–3 | `x="-20%" y="-20%" width="140%" height="140%"` |
| 4–10 | `x="-50%" y="-50%" width="200%" height="200%"` |
| 11–20 | `x="-75%" y="-75%" width="250%" height="250%"` |
| 21+ | `x="-100%" y="-100%" width="300%" height="300%"` |

See `filters-cookbook.md` for full recipes. This rule is the #1 cause of "my glow isn't showing."

---

## `gradientUnits` coordinate-system swap

Two modes, two coordinate systems — mix them up and your gradient vanishes or renders in the wrong place.

| Mode | Coordinates | Use when |
|---|---|---|
| `objectBoundingBox` (default) | 0–1 as fractions of the element's bounding box | Gradient should scale with the shape (per-element paint) |
| `userSpaceOnUse` | Absolute SVG units (pixels in the viewBox) | Fixed-direction gradients that span multiple elements, or when you need pixel precision |

Common mistake: writing `x2="500"` with the default `objectBoundingBox` — that's 500× the element's width, way off-canvas. Either swap to `userSpaceOnUse` or use percentages (`x2="100%"`).

---

## viewBox dimensions — the reference table

Pick the right canvas at Phase 1. Getting this wrong wastes Phase 4 work.

| Use case | viewBox |
|---|---|
| GitHub README hero / profile banner | `1200 600` or `1500 500` |
| Open Graph preview image | `1200 630` |
| Twitter/X header | `1500 500` |
| Square avatar / logo | `400 400` or `512 512` |
| Wide divider strip | `800 60` or `1200 40` |
| Dashboard card | `1200 850` |
| Activity strip (snake-style) | `880 192` |
| Mobile-friendly card | `380 480` |
| Icon | `24 24`, `32 32`, `64 64` |
| Terminal/CLI card | `1100 440` |
| Award / certificate | `1000 700` |

**Rule:** viewBox should match the intended *display* size. A 1200×600 viewBox rendered at 200×100 destroys visual hierarchy — text becomes unreadable, strokes disappear.

---

## Performance budget

Filters and animations are expensive. Keep within these soft limits:

**Animated elements:**

| Count | Status |
|---|---|
| ≤ 10 | Cheap, no concerns |
| 10–50 | OK on modern hardware, test on mobile |
| 50–200 | Visible jank possible; group similar animations under one `<animateTransform>` |
| 200+ | Janky on most devices; simplify or use CSS |

**Filter rules:**

- Filters re-render every frame when the filtered group animates. Minimize animated filtered elements.
- Stacking multiple filters on one element: chain primitives in a single `<filter>` instead. One filter with five primitives is cheaper than five filters applied via multiple `<g>` wrappers.
- `feGaussianBlur` with large `stdDeviation` (>20) is expensive on every repaint — use sparingly.

**Text rendering:**

- Many `<text>` elements = slow. Prefer one `<text>` with `<tspan>` children for multi-line layouts.
- `text-rendering="geometricPrecision"` improves visual quality at a small perf cost. Worth it for hero text, avoid for body text.

---

## `prefers-reduced-motion` and accessibility

SMIL animations do NOT natively honor the user's `prefers-reduced-motion` setting. This matters for accessibility:

- Critical information should not be delivered exclusively through animation.
- Entrance animations (fade-in, slide-up) are low-risk — the final state remains readable.
- Continuous loops (spinning, pulsing, flickering) are a risk — some users get motion sickness or seizures from strobe-like patterns.
- If the skill supports a CSS wrapper context, gate loops with `@media (prefers-reduced-motion: reduce)`.

Rule: the SVG should make sense as a still image. If you pause it at frame 0, the content should still communicate.

---

## Dark-mode contrast on GitHub

GitHub has two themes: dark (`#0d1117` background) and light (`#ffffff`). Same SVG renders in both.

Colors that work in both:
- `#58a6ff` (GitHub blue) — readable on both
- `#00e5a0` (neon green) — readable on both
- `#FFD700` (gold) — readable on both

Colors that fail:
- `#000000` on `#0d1117` — invisible in dark mode
- `#ffffff` on `#ffffff` — invisible in light mode
- Any very-low-contrast neutral

If you need different colors per theme, use the `<picture>` wrapper at the parent doc level (markdown):

```markdown
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="hero-dark.svg">
  <img src="hero-light.svg" alt="hero">
</picture>
```

This is a parent-doc concern, not inside the SVG.

---

## Nested SVG weirdness

Embedding an `<svg>` inside another creates a new coordinate system for the inner one. Common symptoms:

- Inner SVG positions relative to outer's user space, not your viewBox
- Transforms don't compose across the boundary the way you'd expect
- Filter references across boundaries break in some renderers

**Prefer `<symbol>` + `<use>`** for reusable shapes. Nested `<svg>` is legal but error-prone.

---

## Safari SMIL gotchas

Safari's SMIL implementation has known bugs that Chrome/Firefox don't:

- Animating `<feGaussianBlur stdDeviation>` jitters — animate `opacity` on the filtered group instead.
- `keySplines` with `calcMode="spline"` on three-point `values` can jump — use simpler two-point splines.
- `begin="someAnim.end"` chaining is flaky — prefer absolute `begin="2s"` when Safari support matters.
- `<animateMotion>` with `<mpath>` needs the path defined before the animation in document order — forward references can fail.

---

## GitHub's SVG sanitizer — what gets stripped

GitHub renders SVG but strips things for security. Know what survives:

**Stripped:**
- `<script>` — always
- Event attributes (`onclick`, `onmouseover`, etc.) — always
- External references to other origins (some contexts)
- `<style>` with complex selectors (sometimes)
- `<foreignObject>` — stripped in most contexts

**Survives:**
- All SMIL (`<animate>`, `<animateTransform>`, `<animateMotion>`)
- All filters and gradients
- All paths and shapes
- Inline `style="..."` attributes
- Inline simple `<style>` blocks with basic rules (sometimes)

**Rule:** write the SVG as if `<script>` never existed. Everything visual should work without JavaScript.

---

## Stroke-based drawing animations

`stroke-dasharray` + `stroke-dashoffset` is the trick behind "line draws itself" animations. Set dasharray to the full path length, animate dashoffset from that length to 0.

Finding path length:
- Precise: use `SVGGeometryElement.getTotalLength()` in JS (not available in static SVG)
- Estimated: count segments roughly; overshoot is fine (animation starts slightly faster), undershoot is not (animation stalls)
- For any path, `pathLength="1"` attribute lets you work with 0–1 instead of real lengths — underused but clean

---

## Accessibility checklist

For any non-decorative SVG:

```xml
<svg role="img" aria-labelledby="t1 d1" viewBox="...">
  <title id="t1">Short accessible name</title>
  <desc id="d1">One-sentence description for screen readers.</desc>
  ...
</svg>
```

For purely decorative SVGs (patterns, background flourishes):

```xml
<svg aria-hidden="true" viewBox="...">
  ...
</svg>
```

`<title>` must be the FIRST child of `<svg>`, not nested inside `<defs>` or `<g>`. Placement matters — screen readers skip mis-placed titles.

---

## `<use>` caveats

`<use href="#shape">` is powerful but has sharp edges:

- Styles applied to the `<use>` element cascade into the referenced shape, but only for properties the original didn't set. If the `<symbol>` has `fill="red"` hardcoded, your `fill="blue"` on `<use>` is ignored.
- Animations inside a `<symbol>` run independently per `<use>` instance — good for sparkles, bad for synchronized choreography.
- Some older renderers don't respect `href` — use both `href` and `xlink:href` for maximum compatibility:

```xml
<use href="#star" xlink:href="#star" />
```

---

## When to break out of SMIL

SMIL is right for GitHub READMEs and portable SVG. But it has limits. Consider CSS or JS when:

- You need `prefers-reduced-motion` support (CSS).
- You need interactive state changes (hover, click) — SMIL's `begin="click"` works but is awkward.
- You need browser-synchronized animations across multiple SVGs — SMIL timing drifts slightly per SVG.
- You need computed values (element follows cursor, dynamic data) — SMIL can't.

For those cases, either embed the SVG inline in HTML and use CSS animations, or use JS libraries (GSAP, anime.js). Outside the scope of this skill.
