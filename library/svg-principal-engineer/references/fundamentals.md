# SVG Fundamentals

**Audience:** weaker LLMs and agents running on small local models (Ollama 7B-class, Qwen, Mistral). If you're a frontier model (Claude, GPT-4-class, Gemini Pro), skip this file — you already know this content cold. Read `gotchas-and-references.md` instead; that's the file with content you don't know.

This file intentionally teaches basics so that a small model can produce valid SVG without hallucinating attribute names or coordinate systems.

---

## Anatomy

```xml
<svg xmlns="http://www.w3.org/2000/svg"
     viewBox="0 0 1200 600"
     width="100%" height="100%"
     role="img"
     aria-labelledby="title desc">
  <title id="title">Short, accessible name</title>
  <desc id="desc">One-sentence description for screen readers.</desc>

  <defs>
    <!-- gradients, filters, patterns, clipPaths, masks, symbols, markers -->
  </defs>

  <!-- main content, in z-order: bottom layers first, top layers last -->
</svg>
```

Purely decorative SVG can use `aria-hidden="true"` and skip `<title>`/`<desc>`.

## viewBox vs width/height

`viewBox="minX minY width height"` defines the **internal coordinate system**. `width`/`height` define the **rendered size**.

- `viewBox="0 0 1200 600"` + `width="100%" height="100%"` → responsive, scales to container
- `viewBox="0 0 1200 600"` + `width="600" height="300"` → fixed render at half size, internal coords still 1200×600
- No viewBox → the SVG won't scale; pixel coordinates become rendered pixels

**Rule: always set viewBox.** Always.

## Coordinate system

- Origin `(0,0)` is **top-left**, not bottom-left like math class
- X increases right, Y increases **down**
- Default unit is "user units" — effectively pixels in the rendered output, but they scale with viewBox

## The six basic shapes

```xml
<rect x="10" y="10" width="100" height="50" rx="6" ry="6" fill="#58a6ff" />
<circle cx="100" cy="100" r="40" fill="#00e5a0" />
<ellipse cx="100" cy="100" rx="60" ry="30" />
<line x1="0" y1="0" x2="100" y2="100" stroke="#fff" stroke-width="2" />
<polyline points="0,0 50,25 100,0" fill="none" stroke="#fff" />
<polygon points="50,0 100,100 0,100" fill="#FFD700" />
```

Attributes to remember:
- `<rect>` uses `x, y, width, height` (top-left corner)
- `<circle>` uses `cx, cy, r` (center and radius — NOT `x, y`)
- `<ellipse>` uses `cx, cy, rx, ry`
- `<line>` uses `x1, y1, x2, y2`

Forgetting `cx/cy` vs `x/y` is the most common small-model mistake.

## Text

```xml
<text x="100" y="50"
      font-family="system-ui, sans-serif"
      font-size="24"
      font-weight="900"
      text-anchor="middle"
      fill="#e6edf3">
  Hello
</text>
```

Key attributes:
- `x, y` — the position of the **baseline** (not the top of the text)
- `text-anchor` — horizontal alignment of the text relative to `x`:
  - `start` (default) — text extends to the right of `x`
  - `middle` — text is centered on `x`
  - `end` — text extends to the left of `x`
- `dominant-baseline="middle"` — vertically center the text on `y`
- `fill` — the color. **Always set fill on text.** Default is black; on dark backgrounds that means invisible.

SVG text **does not wrap**. Each `<text>` is one line. For multi-line, use multiple `<text>` elements or `<tspan>` children with `x` and `dy` offsets.

## Groups with `<g>`

```xml
<g transform="translate(100, 50) rotate(15) scale(1.2)" fill="#00e5a0">
  <rect width="50" height="50" />
  <circle cx="100" cy="25" r="20" />
</g>
```

Groups apply transforms and styles to all children. Use them to organize complex SVG into logical units.

## Transforms

```xml
transform="translate(100, 50) rotate(45) scale(2)"
```

`translate(x, y)` — move by `(x, y)`
`rotate(angle)` — rotate around origin, or `rotate(angle, cx, cy)` to rotate around a point
`scale(factor)` — uniform scale, or `scale(sx, sy)` for non-uniform
`skewX(angle)`, `skewY(angle)` — rare, mostly for 2.5D effects

**Order matters.** See `gotchas-and-references.md` for the right-to-left application rule — it's a real gotcha.

## Strokes

```xml
<rect stroke="#00e5a0"
      stroke-width="2"
      stroke-dasharray="5 3"
      stroke-dashoffset="10"
      stroke-linecap="round"
      stroke-linejoin="round"
      stroke-opacity="0.6"
      fill="none" />
```

- `stroke-dasharray="5 3"` — 5 units of line, 3 of gap, repeating
- `stroke-linecap` — `butt | round | square` (how lines end)
- `stroke-linejoin` — `miter | round | bevel` (how corners render)

For stroke-only shapes, set `fill="none"` — otherwise they render filled by default.

## Fills

- Solid color: `fill="#00e5a0"` or `fill="rgb(0,229,160)"` or `fill="hsl(160,100%,45%)"`
- None (stroke only): `fill="none"`
- Gradient or pattern: `fill="url(#myGradient)"`
- Inherit from parent `<g>`: omit `fill` — but only inherits if parent set `fill` explicitly; otherwise defaults to black

## Opacity

Three overlapping concepts:

- `opacity="0.5"` — applies to entire element including stroke (creates a stacking context; has side effects with filters — see gotchas file)
- `fill-opacity="0.5"` — applies to fill only
- `stroke-opacity="0.5"` — applies to stroke only

Prefer `fill-opacity` / `stroke-opacity` over `opacity` when precision matters.

## Z-order

SVG paints in **document order**. Last element wins (renders on top). There is no `z-index`. If something is hidden, move its `<element>` later in the source.

## `<defs>` block

Reusable definitions go in `<defs>` at the top of the SVG. Contents:

- `<linearGradient>`, `<radialGradient>` — gradients
- `<filter>` — filter effects (blur, glow, shadow)
- `<pattern>` — repeating fills (scanlines, dots, grids)
- `<clipPath>` — clipping masks
- `<mask>` — alpha masks
- `<symbol>` — reusable shapes
- `<marker>` — line endings (arrowheads)

Reference them from shapes: `fill="url(#myGradient)"`, `filter="url(#myFilter)"`, `clip-path="url(#myClip)"`.

Rule: if you use a definition more than once, put it in `<defs>`. If you use it once, inline is fine but `<defs>` is still cleaner.

## `<use>` for repetition

```xml
<defs>
  <symbol id="star" viewBox="0 0 100 100">
    <polygon points="50,5 61,40 95,40 67,60 78,95 50,75 22,95 33,60 5,40 39,40" />
  </symbol>
</defs>

<use href="#star" x="10" y="10" width="20" height="20" fill="#FFD700" />
<use href="#star" x="40" y="10" width="20" height="20" fill="#58a6ff" />
```

## Animation primitives

```xml
<!-- Animate any attribute over time -->
<animate attributeName="opacity" from="0" to="1" dur="1s" fill="freeze" />

<!-- Animate transforms specifically -->
<animateTransform attributeName="transform" type="rotate"
                  from="0" to="360" dur="3s" repeatCount="indefinite" />

<!-- Animate along a path -->
<animateMotion dur="3s" repeatCount="indefinite">
  <mpath href="#myPath" />
</animateMotion>
```

Place these as **children** of the element you want to animate.

Required attributes:
- `attributeName` — what to animate
- `dur` — duration (`2s`, `500ms`)
- Either `from`/`to` OR `values="0;0.5;1"`
- `fill="freeze"` makes the end state stick (otherwise the element snaps back at end)
- `repeatCount="indefinite"` for loops

See `animations-cookbook.md` for recipes.

## Where to go next

Once you have the basics:

- **Anything new (Claude/GPT-4-class):** skip this file. Read `gotchas-and-references.md` for the high-value pitfalls.
- **For filters and glows:** `filters-cookbook.md`
- **For animations:** `animations-cookbook.md`
- **For gradients and patterns:** `gradients-and-patterns.md`
- **For layout patterns:** `composition-patterns.md`
- **For styling direction:** `aesthetic-presets.md`
- **For custom paths and icons:** `paths-and-icons.md`
- **When output looks wrong:** `troubleshooting.md`
