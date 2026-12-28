# Animations Cookbook

SMIL animations work in all modern browsers including GitHub README rendering. CSS animations are an alternative for web contexts but not portable to GitHub. This cookbook is SMIL-first.

## Table of contents

- [Three core elements](#three-core-elements)
- [Timing and choreography](#timing-and-choreography)
- [Recipe: typewriter reveal](#typewriter-reveal)
- [Recipe: fade-in stagger](#fade-in-stagger)
- [Recipe: slide-up entrance](#slide-up-entrance)
- [Recipe: pulse / breathe](#pulse--breathe)
- [Recipe: traffic-light flicker](#traffic-light-flicker)
- [Recipe: rotating ring](#rotating-ring)
- [Recipe: drawing path (line draws itself)](#drawing-path)
- [Recipe: orbiting element](#orbiting-element)
- [Recipe: sparkle particles](#sparkle-particles)
- [Recipe: rolling scanline](#rolling-scanline)
- [Recipe: gradient sweep](#gradient-sweep)
- [Recipe: choreographed dashboard reveal](#choreographed-dashboard-reveal)
- [Recipe: floating motion](#floating-motion)
- [Recipe: counter / number tick](#counter-tick)
- [Easing tricks](#easing-tricks)
- [Performance budget](#performance-budget)

---

## Three core elements

```xml
<!-- 1. Animate any attribute over time -->
<animate attributeName="opacity" from="0" to="1" dur="1s" fill="freeze" />

<!-- 2. Animate transforms specifically (translate, rotate, scale, skew) -->
<animateTransform attributeName="transform" type="rotate"
                  from="0" to="360" dur="3s" repeatCount="indefinite" />

<!-- 3. Animate along a path -->
<animateMotion dur="3s" repeatCount="indefinite">
  <mpath href="#myPath" />
</animateMotion>
```

Place these as children of the element you want to animate.

## Key attributes

- `attributeName` — what to animate (`opacity`, `cx`, `r`, `stroke-dashoffset`, etc.)
- `from` / `to` — endpoints. Or use `values="0;0.5;1"` for keyframes.
- `dur` — duration: `2s`, `500ms`
- `begin` — when to start: `0s`, `1.5s`, `click`, `otherAnim.end`
- `repeatCount` — `1`, `5`, `indefinite`
- `fill` — `freeze` (stay at end) or `remove` (snap back, default)
- `keyTimes` — explicit timing for `values` keyframes (`"0;0.5;1"` matched against `values`)
- `keySplines` — Bezier easing per segment, requires `calcMode="spline"`

---

## Timing and choreography

**Stagger entrance** — give each element a slightly later `begin` time:

```xml
<g opacity="0">
  <animate attributeName="opacity" from="0" to="1" dur="0.4s" begin="0.0s" fill="freeze" />
</g>
<g opacity="0">
  <animate attributeName="opacity" from="0" to="1" dur="0.4s" begin="0.2s" fill="freeze" />
</g>
<g opacity="0">
  <animate attributeName="opacity" from="0" to="1" dur="0.4s" begin="0.4s" fill="freeze" />
</g>
```

**Sequence one after another** — chain via named animations:

```xml
<animate id="a1" begin="0s" dur="1s" attributeName="opacity" from="0" to="1" fill="freeze" />
<animate id="a2" begin="a1.end" dur="1s" attributeName="x" from="0" to="100" fill="freeze" />
<animate id="a3" begin="a2.end" dur="1s" attributeName="fill-opacity" from="0" to="1" fill="freeze" />
```

**Run forever, but offset start of each loop**:
```xml
<animate attributeName="opacity" values="0;1;0" dur="3s" begin="0s" repeatCount="indefinite" />
<animate attributeName="opacity" values="0;1;0" dur="3s" begin="1s" repeatCount="indefinite" />
```

---

## Typewriter reveal

Reveal text via a `clipPath` whose width animates from 0 to the text's width.

```xml
<defs>
  <clipPath id="cliReveal">
    <rect x="0" y="0" height="40" width="0">
      <animate attributeName="width" from="0" to="800" dur="0.8s" begin="0.5s" fill="freeze" />
    </rect>
  </clipPath>
</defs>

<g clip-path="url(#cliReveal)">
  <text y="20" font-family="monospace" font-size="20" fill="#00e5a0">
    $ npm install everything
  </text>
</g>
```

Add a blinking cursor as a separate element:
```xml
<rect x="800" y="2" width="10" height="22" fill="#00e5a0">
  <animate attributeName="opacity" values="0;1;0" dur="1s" repeatCount="indefinite" />
</rect>
```

---

## Fade-in stagger

```xml
<g>
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="0.0s" fill="freeze" />
    <!-- card 1 content -->
  </g>
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="0.3s" fill="freeze" />
    <!-- card 2 content -->
  </g>
  <g opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="0.6s" fill="freeze" />
    <!-- card 3 content -->
  </g>
</g>
```

---

## Slide-up entrance

Element starts below its target position, rises while fading in.

```xml
<g opacity="0">
  <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1s" fill="freeze" />
  <animateTransform attributeName="transform" type="translate"
                    from="0,30" to="0,0" dur="0.5s" begin="1s" fill="freeze" />
  <!-- card content -->
</g>
```

---

## Pulse / breathe

Soft scale or opacity oscillation.

```xml
<circle r="40" fill="#00e5a0" filter="url(#glow)">
  <animate attributeName="opacity" values="0.6;1;0.6" dur="2s" repeatCount="indefinite" />
</circle>
```

Scale pulse (must use `animateTransform`):
```xml
<g>
  <animateTransform attributeName="transform" type="scale"
                    values="1;1.1;1" dur="2s" repeatCount="indefinite" />
  <circle r="40" />
</g>
```

---

## Traffic-light flicker

For terminal title bars — subtle imperfect blink.

```xml
<style>
  .flicker { animation: flicker 2s infinite; }
  @keyframes flicker { 0%,100% { opacity: 1; } 50% { opacity: 0.85; } }
</style>

<circle cx="0" cy="0" r="7" fill="#ff5f57" class="flicker" />
<circle cx="25" cy="0" r="7" fill="#febc2e" class="flicker" style="animation-delay:0.3s" />
<circle cx="50" cy="0" r="7" fill="#28c840" class="flicker" style="animation-delay:0.6s" />
```

CSS in `<style>` works inline-SVG and on GitHub. For pure SMIL:
```xml
<circle cx="0" cy="0" r="7" fill="#ff5f57">
  <animate attributeName="opacity" values="1;0.85;1" dur="2s" repeatCount="indefinite" />
</circle>
```

---

## Rotating ring

```xml
<g transform="translate(100, 100)">
  <circle r="50" fill="none" stroke="#58a6ff" stroke-width="2" stroke-dasharray="20 10">
    <animateTransform attributeName="transform" type="rotate"
                      from="0" to="360" dur="6s" repeatCount="indefinite" />
  </circle>
</g>
```

For counter-rotating:
```xml
<animateTransform attributeName="transform" type="rotate"
                  from="360" to="0" dur="6s" repeatCount="indefinite" />
```

---

## Drawing path

A line that draws itself. Set `stroke-dasharray` to the path's total length, animate `stroke-dashoffset` from that length to 0.

```xml
<path d="M 0 50 Q 50 0 100 50 T 200 50"
      fill="none" stroke="#00e5a0" stroke-width="2"
      stroke-dasharray="500" stroke-dashoffset="500">
  <animate attributeName="stroke-dashoffset"
           from="500" to="0" dur="2s" begin="0.5s" fill="freeze" />
</path>
```

To find a path's length, use the [getTotalLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGGeometryElement/getTotalLength) API in JS, or estimate (slightly larger than needed = OK, animation just starts faster).

---

## Orbiting element

Element rotates around a center point. Use a wrapping `<g>` whose origin is the orbit center, then translate the child by orbit radius.

```xml
<g transform="translate(200, 200)">
  <!-- orbit ring (decorative) -->
  <circle r="80" fill="none" stroke="#00e5a0" stroke-width="1" stroke-dasharray="4 4" opacity="0.4" />

  <!-- orbiting body -->
  <g>
    <animateTransform attributeName="transform" type="rotate"
                      from="0" to="360" dur="6s" repeatCount="indefinite" />
    <circle cx="80" cy="0" r="6" fill="#00e5a0" filter="url(#glow)" />
  </g>
</g>
```

To keep the orbiting element upright (not rotating with the orbit), counter-rotate inside:
```xml
<g>
  <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite" />
  <g transform="translate(80, 0)">
    <g>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="6s" repeatCount="indefinite" />
      <text>orbiting</text>
    </g>
  </g>
</g>
```

---

## Sparkle particles

Random-looking sparkle dots that fade in and drift outward.

```xml
<g>
  <circle cx="-50" cy="-50" r="2" fill="#FFD700" opacity="0">
    <animate attributeName="opacity" values="0;1;0" dur="2s" begin="0s" repeatCount="indefinite" />
    <animateTransform attributeName="transform" type="translate"
                      values="0,0; -10,-15" dur="2s" repeatCount="indefinite" />
  </circle>
  <circle cx="55" cy="-45" r="1.5" fill="#FFA500" opacity="0">
    <animate attributeName="opacity" values="0;1;0" dur="2.5s" begin="0.8s" repeatCount="indefinite" />
    <animateTransform attributeName="transform" type="translate"
                      values="0,0; 12,-10" dur="2.5s" begin="0.8s" repeatCount="indefinite" />
  </circle>
  <!-- repeat 4-8 times with varying positions, durations, and begin offsets -->
</g>
```

The trick: vary durations between particles (2s, 2.5s, 1.8s) and stagger `begin` so they don't pulse in lockstep.

---

## Rolling scanline

A horizontal line that rolls down a panel — for cyberpunk monitor effect.

```xml
<rect x="0" y="-2" width="300" height="2" fill="#00e5a0" opacity="0.6" filter="url(#neonGreen)">
  <animate attributeName="y" from="-2" to="180" dur="3s" repeatCount="indefinite" />
</rect>
```

---

## Gradient sweep

A moving highlight across an element. Animate the `offset` of gradient stops.

```xml
<defs>
  <linearGradient id="sweep" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0" stop-color="#FFD700" stop-opacity="0">
      <animate attributeName="offset" values="-0.3;1.3" dur="3s" repeatCount="indefinite" />
    </stop>
    <stop offset="0.1" stop-color="#FFD700" stop-opacity="0.8">
      <animate attributeName="offset" values="-0.2;1.4" dur="3s" repeatCount="indefinite" />
    </stop>
    <stop offset="0.2" stop-color="#FFD700" stop-opacity="0">
      <animate attributeName="offset" values="-0.1;1.5" dur="3s" repeatCount="indefinite" />
    </stop>
  </linearGradient>
</defs>

<rect width="500" height="60" fill="url(#sweep)" />
```

---

## Choreographed dashboard reveal

Multi-stage entrance for a complex SVG. This is the pattern from the user's reference work.

```
Time   Action
-----  --------------------------------------------------
0.0s   SVG appears, frame fades in
0.5s   Header/titlebar reveals
0.5s   Typewriter command starts (clip-path width 0→full)
1.3s   "> Initializing..." line fades in
1.5s   Card 1 slides up + fades in
2.0s   Card 2 slides up + fades in
2.5s   Card 3 slides up + fades in (or stat block animates)
3.0s   Footer system status text fades in
```

Implement via cascaded `begin` times (see [Sequence](#timing-and-choreography)).

---

## Floating motion

Subtle bob — element moves vertically a few pixels and back.

```xml
<style>
  @keyframes float { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
  .floating { animation: float 3s ease-in-out infinite; }
</style>

<g class="floating">
  <!-- element content -->
</g>
```

SMIL version:
```xml
<g>
  <animateTransform attributeName="transform" type="translate"
                    values="0,0; 0,-4; 0,0" dur="3s" repeatCount="indefinite" />
</g>
```

---

## Counter tick

Animate a number from 0 to N. SMIL doesn't natively animate text, but you can fake it via `<text>` with `<set>` keyframes, or via `values` on a `<text>` if the engine supports it (works in most browsers, including GitHub).

```xml
<text x="100" y="50" font-family="monospace" font-size="32" fill="#00e5a0">
  <animate attributeName="textContent" values="0;25;50;75;100" dur="2s" fill="freeze" />
</text>
```

⚠️ `attributeName="textContent"` is not universally supported in all SVG renderers. For GitHub READMEs, prefer revealing pre-written text via clip-path (no animation of the text itself).

Reliable alternative — render the final number, fade in:
```xml
<text x="100" y="50" font-family="monospace" font-size="32" fill="#00e5a0" opacity="0">
  100
  <animate attributeName="opacity" from="0" to="1" dur="0.6s" begin="2s" fill="freeze" />
</text>
```

---

## Easing tricks

Linear is the default. For natural motion, use `keyTimes` + `keySplines`:

```xml
<animate attributeName="opacity"
         values="0;1"
         keyTimes="0;1"
         calcMode="spline"
         keySplines="0.4 0 0.2 1"   <!-- ease-out -->
         dur="0.6s" fill="freeze" />
```

Common easing curves (`keySplines`):
- `0.42 0 1 1` — ease-in
- `0 0 0.58 1` — ease-out
- `0.42 0 0.58 1` — ease-in-out
- `0.4 0 0.2 1` — material design standard
- `0.34 1.56 0.64 1` — bouncy ease-out (overshoot)

---

## Performance budget

Animations cost CPU/GPU. Keep counts reasonable:

| Element count | Status |
|---|---|
| ≤ 10 animated elements | Cheap, no concerns |
| 10–50 | OK on modern hardware; test on mobile |
| 50–200 | Visible jank possible; group similar animations |
| 200+ | Likely janky; consider CSS transforms or simplify |

**Optimization patterns:**
- Animate transforms (compositor layer) over `cx`/`cy`/`x`/`y` (layout) when possible
- Avoid animating large filtered groups simultaneously — filters re-render every frame
- Use `repeatCount` with reasonable values; `indefinite` on 100 elements drains battery
- `prefers-reduced-motion`: SMIL doesn't natively honor it; for accessibility, keep critical info non-animated

---

## Animation in GitHub READMEs

GitHub's README sanitizer **allows SMIL** but strips `<script>`, `<style>` (some cases), and inline event handlers. SMIL `<animate>`, `<animateTransform>`, `<animateMotion>` work. CSS animations inside `<style>` work in many cases but less reliable than SMIL. Prefer SMIL for GitHub.

---

# Advanced Techniques

The rest of this file goes beyond the recipe cookbook into techniques that produce cinematic, distinctive motion. Use when the brief calls for "dramatic", "cinematic", "particle system", "choreographed", "3D feel", or "physics".

## Motion paths with arbitrary curves

`<animateMotion>` moves an element along any SVG path — straight lines, arcs, Beziers, spiral orbits, Lissajous curves. The element follows the path's tangent by default, giving natural curvature.

```xml
<defs>
  <!-- The motion path (hidden, used only for the motion definition) -->
  <path id="orbitCurve" d="M 100 300 C 200 100, 400 100, 500 300 S 800 500, 900 300"
        fill="none" stroke="none" />
</defs>

<!-- Element that follows the curve -->
<circle r="8" fill="#00e5a0" filter="url(#neonGreen)">
  <animateMotion dur="6s" repeatCount="indefinite" rotate="auto">
    <mpath href="#orbitCurve" />
  </animateMotion>
</circle>
```

Attributes:
- `rotate="auto"` — element rotates to align with path tangent (point in direction of motion)
- `rotate="auto-reverse"` — same but backwards
- `rotate="0"` — no rotation; element stays upright
- `keyPoints="0;0.5;1"` + `keyTimes="0;0.5;1"` — non-linear speed along the path

**Tangent-aware rotation is the trick** that makes an arrow actually point where it's going. Essential for rockets, comets, rotating planets.

## Path morphing

Animate the `d` attribute to transform one shape into another. Both shapes must have the **same number and type of path commands** — `M L C L Z` morphing to `M L C L Z` works, `M L L Z` to `M C Z` breaks.

```xml
<path fill="#00e5a0">
  <animate attributeName="d" dur="2s" repeatCount="indefinite"
           values="M 50 0 L 100 100 L 0 100 Z;
                   M 50 20 L 100 80 L 0 80 Z;
                   M 50 0 L 100 100 L 0 100 Z" />
</path>
```

For morphing between radically different shapes:
1. Draw both in vector software (Figma, Illustrator)
2. Ensure both paths have identical command sequences (add redundant points if needed)
3. Or use a tool like `flubber` offline to normalize the paths before embedding

Common uses: logo reveals, icon transitions, organic blob animations.

## Particle systems with deterministic pseudo-randomness

SMIL can't call random numbers, but you can simulate particle systems by generating many animated elements with **staggered begin times and varying durations**. The visual effect is indistinguishable from real randomness if you vary enough parameters.

```xml
<g id="particles">
  <!-- Particle 1 -->
  <circle cx="0" cy="0" r="2" fill="#FFD700" opacity="0">
    <animate attributeName="opacity" values="0;1;0" dur="1.8s" begin="0.0s" repeatCount="indefinite" />
    <animateTransform attributeName="transform" type="translate"
                      values="0,0; -30,-50" dur="1.8s" begin="0.0s" repeatCount="indefinite" />
  </circle>
  <!-- Particle 2 -->
  <circle cx="0" cy="0" r="1.5" fill="#FFD700" opacity="0">
    <animate attributeName="opacity" values="0;1;0" dur="2.3s" begin="0.4s" repeatCount="indefinite" />
    <animateTransform attributeName="transform" type="translate"
                      values="0,0; 40,-45" dur="2.3s" begin="0.4s" repeatCount="indefinite" />
  </circle>
  <!-- 6-20 more particles, each with unique duration (1.5-3s range),
       unique begin (0-2s staggered), unique translation endpoint -->
</g>
```

**Pattern:** vary THREE things per particle — duration, begin offset, endpoint. Two is not enough to defeat the eye's pattern-detection.

Use for sparkles, embers, rain, ambient dust, confetti, magical auras.

## Physics-feel easing (overshoot, bounce, elastic)

Linear motion looks robotic. Real objects accelerate, decelerate, overshoot, and settle. `keySplines` with cubic Bezier control points simulates this.

```xml
<animate attributeName="opacity"
         values="0;1"
         keyTimes="0;1"
         calcMode="spline"
         keySplines="0.34 1.56 0.64 1"  <!-- overshoot -->
         dur="0.6s" fill="freeze" />
```

Curated Bezier curves for physics feel:

| Feel | `keySplines` | Use case |
|---|---|---|
| Ease-in | `0.42 0 1 1` | Exits, things leaving the viewport |
| Ease-out | `0 0 0.58 1` | Entrances, natural settle |
| Ease-in-out | `0.42 0 0.58 1` | Transitions, state changes |
| Material standard | `0.4 0 0.2 1` | Google Material Design default |
| Overshoot (back) | `0.34 1.56 0.64 1` | Bouncy arrival, spring feel |
| Anticipation | `0.68 -0.55 0.27 1.55` | Wind-up before launch |
| Elastic | Use `values` with multiple keypoints: `0;1.15;0.95;1.05;1` | Jelly / spring settling |

Rule: **exits use ease-in, entrances use ease-out**. Violating this feels wrong even when viewers can't articulate why.

## 2.5D — fake depth with scale and skew

SVG is 2D; it has no real Z-axis. But you can simulate rotation around a Y-axis (the "card flip" effect) by combining `scaleX` with opacity.

```xml
<g>
  <animateTransform attributeName="transform" type="scale"
                    values="1,1; 0.01,1; 1,1"
                    keyTimes="0;0.5;1"
                    dur="1.2s" repeatCount="indefinite" />
</g>
```

At `0.5` keyTime, `scaleX` is near zero — the card is "edge-on." Flip content at the midpoint via opacity swap on front/back children. Combine with a subtle skew for more realism:

```xml
<animateTransform attributeName="transform" type="skewX"
                  values="0;10;0;-10;0"
                  keyTimes="0;0.25;0.5;0.75;1"
                  dur="1.2s" repeatCount="indefinite"
                  additive="sum" />
```

`additive="sum"` stacks this transform on top of the scale. Essential for combining transforms.

Use for card flips, coin spins, text reveals with rotation.

## Choreographed multi-stage with branching

Long sequences shouldn't be a flat list of `begin="Xs"`. Use `begin="otherAnim.end+0.5s"` references to build a dependency graph. If one stage is slowed down, everything downstream shifts naturally.

```xml
<!-- Stage 1: header -->
<animate id="headerFade" attributeName="opacity" from="0" to="1" dur="0.5s" begin="0s" fill="freeze" />

<!-- Stage 2: typewriter starts AFTER header -->
<animate id="typeStart" attributeName="width" from="0" to="800"
         dur="0.8s" begin="headerFade.end" fill="freeze" />

<!-- Stage 3: three cards cascade AFTER typewriter, each offset -->
<animate id="card1" attributeName="opacity" from="0" to="1"
         dur="0.4s" begin="typeStart.end+0.2s" fill="freeze" />
<animate id="card2" attributeName="opacity" from="0" to="1"
         dur="0.4s" begin="card1.begin+0.2s" fill="freeze" />
<animate id="card3" attributeName="opacity" from="0" to="1"
         dur="0.4s" begin="card2.begin+0.2s" fill="freeze" />

<!-- Stage 4: footer AFTER all cards -->
<animate attributeName="opacity" from="0" to="1"
         dur="0.5s" begin="card3.end+0.3s" fill="freeze" />
```

Watch out for Safari — Safari's chained `begin` with arithmetic (`+0.2s`) is fragile. If targeting Safari, consider absolute timing as a fallback.

## Branching via `begin` with events

SMIL supports event-triggered animations:

```xml
<rect fill="#00e5a0">
  <animate attributeName="fill" from="#00e5a0" to="#58a6ff"
           dur="0.3s" begin="click" fill="freeze" />
</rect>
```

Events: `click`, `mouseover`, `mouseout`, `focus`, `blur`. On GitHub READMEs these don't work (READMEs are static). Use only for interactive embedding contexts (web, apps).

## Filter-parameter animation

You can animate primitives inside a `<filter>`. This is how you get pulsing glows that actually breathe:

```xml
<filter id="breathingGlow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="3" result="blur">
    <animate attributeName="stdDeviation"
             values="3;8;3" dur="3s" repeatCount="indefinite" />
  </feGaussianBlur>
  <feMerge>
    <feMergeNode in="blur" />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

**Pitfall (Safari):** animating `stdDeviation` jitters in Safari. Workaround: wrap the filtered group in `<g opacity="1">` and animate the `<g>`'s `opacity` between `0.8` and `1.0` instead — it reads as a pulsing glow even though the filter itself is static.

## Animating gradient offsets for "sweep" or "scan" effects

Animate `stop-color` or `offset` on `<stop>` elements to get moving highlights, shimmer, holographic effects. See `filters-cookbook.md` → Holographic shimmer for the pattern. Additional application: color-cycling brand text:

```xml
<defs>
  <linearGradient id="cycle" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%">
      <animate attributeName="stop-color"
               values="#ff0080; #00ffff; #FFD700; #00e5a0; #ff0080"
               dur="8s" repeatCount="indefinite" />
    </stop>
    <stop offset="100%">
      <animate attributeName="stop-color"
               values="#00e5a0; #ff0080; #00ffff; #FFD700; #00e5a0"
               dur="8s" repeatCount="indefinite" />
    </stop>
  </linearGradient>
</defs>
<text fill="url(#cycle)">RAINBOW</text>
```

## Staggered mass reveal (100+ elements in a wave)

For "matrix rain", "data visualization reveal", "grid of pixels lighting up" — use a computed offset based on element position.

Technique: generate the SVG programmatically (or accept that for a large grid, each element needs its own `begin` offset). The offset formula for a wave from top-left:

```
begin = (row * 0.05s) + (col * 0.02s)
```

This gives a diagonal sweep. Vary the multipliers for vertical-only, horizontal-only, or radial waves.

For grids of 100+ elements: consider grouping animated elements into rows, animating entire rows as one `<g>` with a single stagger. 100 individual animations is OK; 1000 is janky on most hardware.

## Camera-feel: slow zoom on focal element

```xml
<g>
  <animateTransform attributeName="transform" type="scale"
                    values="1; 1.03; 1"
                    keyTimes="0; 0.5; 1"
                    dur="12s" repeatCount="indefinite"
                    calcMode="spline"
                    keySplines="0.4 0 0.6 1; 0.4 0 0.6 1" />
  <!-- hero content here -->
</g>
```

Scale range 1.0→1.03 is subtle; viewers register it as "the image is breathing" without noticing the motion. Pair with a counter-zoom on a decorative overlay layer for Ken Burns effect.

## Long-duration ambience loops

Background elements should not compete with focal animation. Use very long durations (15-60s) and tiny amplitudes:

- Background drift: `dur="30s"` translate `(0,0) → (5,-3)` and back
- Slow color shift: `dur="60s"` stop-color cycling through three muted hues
- Subtle rotation: `dur="45s"` rotate `0 → 360` on a decorative ring

These create a sense of "living" without visual noise.

## Reveal-on-scroll analog (page load choreography)

SVG can't detect scroll, but you can simulate "this reveals when the page loads" by using `begin="0s"` with staggered start for the intended reading order. Combine with slight vertical translation from `y="10"` to `y="0"` for a "settling into place" feel.

Use when the SVG is a hero graphic — the first thing users see after page paint.

## Performance for heavy animation

Cinematic SVG with lots of motion risks jank. Priority order:

1. Animate `transform` (compositor layer) over `cx/cy/x/y` (layout). `animateTransform` is always better than animating positional attrs.
2. One filter on a parent `<g>` is cheaper than filters on 10 children.
3. Avoid animating `stdDeviation` — it forces filter re-render every frame.
4. Don't animate `<path d>` unless morphing is required — path recomputation is expensive.
5. For more than 50 animated elements, batch by wrapping in a group with one shared animation.
6. Test on the actual target platform — desktop Chrome ≠ mobile Safari ≠ GitHub README.
