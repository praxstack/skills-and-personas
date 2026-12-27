# Troubleshooting

When SVG output looks wrong, check these in order.

## Filter is invisible / glow is clipped

**Symptom:** Filter applied, but no glow visible — or glow is sharply cut off.
**Cause:** Default filter region is `x="-10%" y="-10%" width="120%" height="120%"`, which clips bigger blurs.
**Fix:** Set explicit large region:
```xml
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
```
For very strong blurs (`stdDeviation > 10`), use `300%` or larger.

## Animation doesn't run

**Possible causes:**
1. Missing `attributeName` — animations need to know what they're animating.
2. Wrong type — `<animate>` for most attrs, `<animateTransform>` for `transform`.
3. Browser SMIL support — Chrome/Firefox/Safari support SMIL; older IE does not. GitHub READMEs render SMIL fine.
4. `begin` time references undefined animation — check the `id` you reference exists.
5. Animation inside `<defs>` — animations only run when their parent renders.

## Text is invisible on dark background (or vice versa)

**Cause:** Forgot to set fill, defaults to black.
**Fix:** Explicitly set fill on every `<text>` element, especially on dark backgrounds.

```xml
<text x="100" y="50" fill="#e6edf3">visible on dark</text>
```

## Text is centered on wrong point

**Cause:** Default `text-anchor` is `start` (left edge).
**Fix:** Set `text-anchor="middle"` AND make sure x is the center point you want.

```xml
<text x="600" y="50" text-anchor="middle">centered at x=600</text>
```

## Element appears in wrong location

**Common causes:**
1. Confusing `transform` order — transforms apply right-to-left in a single attribute. `translate(100,0) rotate(45)` rotates first, then translates.
2. SVG y-axis is flipped — y increases downward.
3. Group transform stacks — child element coordinates are relative to group's transformed origin.
4. viewBox vs width mismatch — element at x=100 in viewBox 0 0 1200 600 renders at different pixel position depending on `width` attribute.

## Gradient doesn't show

**Causes:**
1. `fill="url(#myGrad)"` references nonexistent ID — typo.
2. Gradient has no `<stop>` children.
3. `gradientUnits="objectBoundingBox"` (default) but you specified pixel coordinates — switch to `userSpaceOnUse`.

## Nested SVG looks weird

If embedding one SVG inside another, the inner SVG creates its own coordinate system. Use `<symbol>` + `<use>` instead for icon reuse.

## Animation flickers in Safari but not Chrome

Known Safari SMIL bugs. Workarounds:
- Avoid animating `<feGaussianBlur stdDeviation>` — animate `opacity` of the filtered group instead.
- Avoid `keySplines` with `calcMode="spline"` on non-trivial values — use simpler easing.
- For animation chaining, prefer absolute `begin="2s"` over `begin="anim1.end"` if Safari is a hard requirement.

## Animation works in browser but not in GitHub README

GitHub sanitizes SVG. What gets stripped:
- `<script>` always
- Event attributes (`onclick`, `onload`, etc.)
- External references in some contexts
- `<style>` sometimes

What works:
- All SMIL animations (`<animate>`, `<animateTransform>`, `<animateMotion>`)
- All filters and gradients
- All paths

If your README SVG isn't animating, it's likely you're using CSS-only animations in `<style>`. Convert to SMIL.

## SVG is too big in file size

Common causes:
- Unminified path data
- Large embedded raster images via `<image>` href
- Repeated identical paths — should use `<use>` with `<symbol>`
- Excessive precision in path coordinates (`d="M 10.0000 20.0000"` — drop trailing zeros)

Tools: SVGO (Node.js CLI), or paste into svgomg.net.

## Colors look wrong on some monitors

**Cause:** sRGB vs P3 color space, or system dark-mode applying CSS filters.
**Mitigations:**
- Test in both light and dark modes.
- Use hex codes with sufficient contrast (WCAG AA: 4.5:1 for body text on background).
- For GitHub READMEs supporting both themes, use `<picture>` with `prefers-color-scheme`:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="light.svg" />
  <img src="dark.svg" alt="..." />
</picture>
```

## SVG looks tiny

**Cause:** No `width`/`height` set, browser defaults to 300×150.
**Fix:** Set `width="100%"` and `height="100%"` (or specific dimensions). Always also set `viewBox`.

## Text doesn't wrap

SVG `<text>` doesn't wrap automatically. Options:
1. Manually break into multiple `<text>` elements with different `y`.
2. Use `<tspan>` with `dy` for line spacing:
```xml
<text x="100" y="50" font-size="14">
  <tspan x="100" dy="0">First line</tspan>
  <tspan x="100" dy="20">Second line</tspan>
  <tspan x="100" dy="20">Third line</tspan>
</text>
```
3. Use `<foreignObject>` to embed HTML (only works in browsers, not GitHub).

## Stroke disappears at small sizes

`stroke-width` is in user units. If your SVG renders at 50% size, a 1px stroke becomes 0.5px and may render as 0 (disappear) or 1 (look thicker than intended).

**Fix:** Use `vector-effect="non-scaling-stroke"` to keep stroke width constant regardless of zoom:
```xml
<rect stroke="#000" stroke-width="1" vector-effect="non-scaling-stroke" />
```

## Performance: animation is janky

**Diagnose:**
- Open DevTools → Performance → record while animation runs.
- Many filtered elements animating simultaneously? That's the cost.
- Animations on `x`, `y`, `cx`, `cy`, `width`, `height` trigger layout (slower).

**Fix:**
- Animate `transform` (translate/scale/rotate) instead — runs on compositor.
- Reduce filtered element count.
- Lower animation count or stagger more.
- For GitHub READMEs, you can't profile — just keep things reasonable.

## Scanline / pattern overlay bleeds outside rounded card

**Symptom:** You have a rounded card (`rx="16"`) with a scanline pattern overlay, but the scanlines render as a sharp-edged rectangle that extends past the rounded corners — sometimes appearing as a separate panel below the card.

**Cause:** A `<rect width="100%" height="100%" fill="url(#scanlines)" />` placed independently of the card frame doesn't know about the card's rounded shape. It paints a flat rectangle over the whole canvas.

**Fix:** Wrap all internal layers (background, scanlines, content) in a `<g>` with `clip-path` referencing the card's rounded shape. Put the visible border rect ON TOP, outside the clip, so the rounded edge is clean.

```xml
<defs>
  <clipPath id="cardClip">
    <rect width="1100" height="440" rx="16" />
  </clipPath>
</defs>

<!-- All inner layers clipped to rounded card -->
<g clip-path="url(#cardClip)">
  <rect width="1100" height="440" fill="url(#bgGradient)" />
  <rect width="1100" height="440" fill="url(#scanlines)" />  <!-- conforms to round corners now -->
  <!-- ...content... -->
</g>

<!-- Border on top, NOT clipped, for clean stroke -->
<rect width="1100" height="440" rx="16" fill="none" stroke="#21262d" stroke-width="2" />
```

This is a common bug because patterns and scanline rects are usually written as canvas-spanning overlays without thinking about the card's clip region.

## Empty / placeholder example renders as hollow card

If a template SVG ships with `[BRACKETED_PLACEHOLDERS]` only, viewers see a mostly empty rounded box. Templates should either ship with realistic demo content (so the aesthetic is visible) AND clearly comment that the content is replaceable, OR ship as a minified skeleton labeled "TEMPLATE — fill in content". Don't let a hollow placeholder masquerade as a finished example.

## SVG renders blank

**Possible causes:**
1. No `viewBox` and no `width`/`height` — element is 0×0 or default 300×150 with content outside it.
2. All elements have `display:none` or `visibility:hidden` (check parent CSS).
3. Coordinates are way outside viewBox (e.g., element at x=-9999).
4. Fill matches background.
5. SVG is inside a `<defs>` and not used.

## Validation

Run `scripts/validate.js` (Node.js) on your output. It catches:
- Missing viewBox
- Filter without explicit region
- Unclosed tags (basic XML validation)
- Reference to undefined IDs
- Animations without `dur` or `begin`

## When all else fails

- Check the SVG renders correctly when opened directly in a browser (drag the file into a tab).
- If it works in browser but not in your context, the issue is the host (GitHub sanitization, CSS scoping, etc.) — not the SVG.
- Open the rendered SVG in DevTools' Elements tab to inspect computed styles.
- Try the simplest possible repro to isolate the broken element.
