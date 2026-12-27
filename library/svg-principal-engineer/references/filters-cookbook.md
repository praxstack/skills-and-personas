# Filters Cookbook

Copy-paste filter recipes. **Always set the filter region** — `x="-50%" y="-50%" width="200%" height="200%"` — for any filter that blurs, glows, or expands beyond source bounds. Default region clips your effect.

## Table of contents

- [Neon glow](#neon-glow) — most common, drives the cyberpunk aesthetic
- [Soft glow](#soft-glow) — subtler version
- [Drop shadow](#drop-shadow) — proper one, not the deprecated attribute
- [Inner shadow](#inner-shadow) — feels like inset
- [Ultra glow](#ultra-glow) — dramatic, for hero text
- [Goldglow / colored glow](#colored-glow) — flooded color
- [Glassmorphism](#glassmorphism) — frosted glass
- [Holographic shimmer](#holographic-shimmer) — moving gradient through text
- [Distressed / grunge texture](#distressed-grunge) — noise overlay
- [Chromatic aberration](#chromatic-aberration) — RGB split
- [Scanline overlay (filter form)](#scanline-overlay) — CRT scanlines
- [Pixel-art crisp](#pixel-art-crisp) — preserve hard edges
- [Vignette](#vignette) — darkened edges
- [Embossed metal](#embossed-metal) — beveled look

---

## Neon glow

The signature effect for cyberpunk, terminal, and tech aesthetics. Doubles or triples the blur via `feMerge` for intensity.

```xml
<filter id="neonGreen" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="3" result="blur" />
  <feMerge>
    <feMergeNode in="blur" />
    <feMergeNode in="blur" />        <!-- merge twice for thicker glow -->
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

Apply to any element: `<text filter="url(#neonGreen)">...</text>`.

For a stronger glow, set `stdDeviation="5"` or `stdDeviation="8"` and add a third `<feMergeNode in="blur" />`.

**Pitfall:** Glow color = element's own color. To force a glow color independent of source, see [Colored glow](#colored-glow).

---

## Soft glow

Subtler — for ambient dashboard cards, secondary elements.

```xml
<filter id="softGlow" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur stdDeviation="1.5" result="blur" />
  <feMerge>
    <feMergeNode in="blur" />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

---

## Drop shadow

The proper SVG way (not the deprecated `filter="dropshadow(...)"` attribute):

```xml
<filter id="dropShadow" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="3" />
  <feOffset dx="2" dy="4" result="offsetblur" />
  <feFlood flood-color="#000" flood-opacity="0.4" />
  <feComposite in2="offsetblur" operator="in" />
  <feMerge>
    <feMergeNode />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

Modern alternative — single primitive (works in all current browsers):
```xml
<filter id="ds">
  <feDropShadow dx="2" dy="4" stdDeviation="3" flood-color="#000" flood-opacity="0.4" />
</filter>
```

---

## Inner shadow

Cards that look pressed-in.

```xml
<filter id="innerShadow" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="2" />
  <feOffset dx="0" dy="2" />
  <feComposite in2="SourceAlpha" operator="arithmetic" k2="-1" k3="1" result="shadowDiff" />
  <feFlood flood-color="#000" flood-opacity="0.5" />
  <feComposite in2="shadowDiff" operator="in" />
  <feComposite in2="SourceGraphic" operator="over" />
</filter>
```

---

## Ultra glow

For hero text, focal points. Multiple stacked blurs.

```xml
<filter id="ultraGlow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="10" result="blur" />
  <feMerge>
    <feMergeNode in="blur" />
    <feMergeNode in="blur" />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

Pair with `<animate>` on `stdDeviation` for a pulsing aura:
```xml
<feGaussianBlur stdDeviation="10" result="blur">
  <animate attributeName="stdDeviation" values="6;14;6" dur="2s" repeatCount="indefinite" />
</feGaussianBlur>
```

---

## Colored glow

Force the glow to a specific color regardless of source element color. The `feFlood` + `feComposite` pattern.

```xml
<filter id="goldGlow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="6" result="blur" />
  <feFlood flood-color="#FFD700" flood-opacity="0.4" />
  <feComposite in2="blur" operator="in" />
  <feMerge>
    <feMergeNode />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

Use any color: cyan glow → `flood-color="#00ffff"`, magenta → `#ff00ff`, etc.

---

## Glassmorphism

Frosted-glass card effect. SVG version is approximate (true glassmorphism wants `backdrop-filter` which only works in CSS); for SVG, simulate with semi-transparent fill + blurred backdrop.

```xml
<defs>
  <filter id="glass" x="-20%" y="-20%" width="140%" height="140%">
    <feGaussianBlur in="BackgroundImage" stdDeviation="10" />
    <feComposite in2="SourceGraphic" operator="in" />
  </filter>
</defs>

<!-- enable BackgroundImage capture on the parent -->
<g style="enable-background:new">
  <rect ... fill="white" fill-opacity="0.1" stroke="white" stroke-opacity="0.2"
        filter="url(#glass)" />
</g>
```

`enable-background` is deprecated but still works. For modern: prefer CSS+HTML for true glassmorphism, use SVG version only when SVG-only is required.

Cheaper visual approximation (no real backdrop blur):
```xml
<rect fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.15)" stroke-width="1" />
```
Combined with a noisy gradient overlay, looks convincingly glass-like.

---

## Holographic shimmer

A gradient that moves across an element. Use a `linearGradient` with animated `offset` stops, then mask through your text.

```xml
<defs>
  <linearGradient id="shimmer" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="-0.3" stop-color="#FFD700" stop-opacity="0.3">
      <animate attributeName="offset" values="-0.3;1.3" dur="3s" repeatCount="indefinite" />
    </stop>
    <stop offset="-0.2" stop-color="#ffffff" stop-opacity="1">
      <animate attributeName="offset" values="-0.2;1.4" dur="3s" repeatCount="indefinite" />
    </stop>
    <stop offset="-0.1" stop-color="#FFD700" stop-opacity="0.3">
      <animate attributeName="offset" values="-0.1;1.5" dur="3s" repeatCount="indefinite" />
    </stop>
  </linearGradient>
</defs>

<text fill="url(#shimmer)" ...>HOLOGRAPHIC</text>
```

For rainbow holographic, replace gold with `hsl()` rotation:
```xml
<stop offset="0">
  <animate attributeName="stop-color"
           values="#ff0080;#00ff80;#0080ff;#ff0080" dur="4s" repeatCount="indefinite" />
</stop>
```

---

## Distressed / grunge

Noise via `feTurbulence` + `feDisplacementMap`. Adds organic texture.

```xml
<filter id="grunge">
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" result="noise" />
  <feDisplacementMap in="SourceGraphic" in2="noise" scale="3" />
</filter>
```

Higher `baseFrequency` = finer grain. Higher `scale` = more distortion.

For paper-like grain, lower opacity:
```xml
<filter id="paperGrain">
  <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" result="noise" />
  <feColorMatrix in="noise" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.15 0" />
  <feComposite in2="SourceGraphic" operator="in" />
</filter>
```

---

## Chromatic aberration

RGB channel split — gives a CRT/glitch look. Apply to whole groups.

```xml
<filter id="chromaSplit" x="-10%" y="-10%" width="120%" height="120%">
  <feColorMatrix in="SourceGraphic" type="matrix"
                 values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="r" />
  <feOffset in="r" dx="-2" dy="0" result="r-shifted" />

  <feColorMatrix in="SourceGraphic" type="matrix"
                 values="0 0 0 0 0  0 1 0 0 0  0 0 0 0 0  0 0 0 1 0" result="g" />

  <feColorMatrix in="SourceGraphic" type="matrix"
                 values="0 0 0 0 0  0 0 0 0 0  0 0 1 0 0  0 0 0 1 0" result="b" />
  <feOffset in="b" dx="2" dy="0" result="b-shifted" />

  <feMerge>
    <feMergeNode in="r-shifted" />
    <feMergeNode in="g" />
    <feMergeNode in="b-shifted" />
  </feMerge>
</filter>
```

---

## Scanline overlay

CRT scanlines via pattern (filter form below; pattern form in `gradients-and-patterns.md`).

```xml
<defs>
  <pattern id="scanlines" width="4" height="4" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" fill="#ffffff" opacity="0.03" />
  </pattern>
</defs>

<rect width="100%" height="100%" fill="url(#scanlines)" pointer-events="none" />
```

For animated scanlines (rolling line):
```xml
<rect x="0" y="0" width="100%" height="2" fill="#00e5a0" opacity="0.4" filter="url(#neonGreen)">
  <animate attributeName="y" from="0" to="600" dur="3s" repeatCount="indefinite" />
</rect>
```

---

## Pixel-art crisp

Prevent anti-aliasing on tiny graphics:
```xml
<g shape-rendering="crispEdges">
  <!-- pixel art rects here -->
</g>
```

Or for the whole SVG: add `shape-rendering="crispEdges"` to the root `<svg>`.

For text: `text-rendering="geometricPrecision"` keeps it sharp.

---

## Vignette

Darkened edges via radial gradient + multiply.

```xml
<defs>
  <radialGradient id="vignette" cx="50%" cy="50%" r="70%">
    <stop offset="60%" stop-color="#000" stop-opacity="0" />
    <stop offset="100%" stop-color="#000" stop-opacity="0.7" />
  </radialGradient>
</defs>

<rect width="100%" height="100%" fill="url(#vignette)" pointer-events="none" />
```

---

## Embossed metal

Brushed/embossed feel via `feSpecularLighting`.

```xml
<filter id="emboss" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="2" result="blur" />
  <feSpecularLighting in="blur" surfaceScale="5" specularConstant="0.75"
                      specularExponent="20" lighting-color="#fff" result="spec">
    <fePointLight x="-50" y="-100" z="200" />
  </feSpecularLighting>
  <feComposite in="spec" in2="SourceAlpha" operator="in" result="specOut" />
  <feComposite in="SourceGraphic" in2="specOut" operator="arithmetic"
               k1="0" k2="1" k3="1" k4="0" />
</filter>
```

---

## Filter region rule (the one you'll forget)

```xml
<!-- WRONG — glow gets clipped to source bounds -->
<filter id="glow">
  <feGaussianBlur stdDeviation="5" />
</filter>

<!-- RIGHT — glow has room to breathe -->
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="5" />
</filter>
```

The bigger your `stdDeviation`, the bigger the region needs to be. For `stdDeviation="20"` on a 100px element, even `200%` may be tight — go to `300%`.

## Combining filters

Apply multiple filters by stacking — filter on a group inherits from group's children:

```xml
<g filter="url(#dropShadow)">
  <text filter="url(#neonGlow)">stacked</text>
</g>
```

Or chain primitives in one filter (faster):
```xml
<filter id="combined" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="3" result="b1" />
  <feOffset in="b1" dx="2" dy="2" result="shadow" />
  <feMerge>
    <feMergeNode in="shadow" />
    <feMergeNode in="b1" />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

---

# Advanced Primitives

The primitives below are lower-level. Use when off-the-shelf recipes above don't match the brief.

## `feConvolveMatrix` — custom kernels

Apply arbitrary convolution kernels for sharpen, edge detect, hand-rolled blurs. Powerful but easy to misuse.

**Edge detection (Laplacian):**
```xml
<filter id="edgeDetect" x="-10%" y="-10%" width="120%" height="120%">
  <feConvolveMatrix order="3"
    kernelMatrix="0 -1 0
                  -1 4 -1
                  0 -1 0" />
</filter>
```

**Sharpen:**
```xml
<filter id="sharpen" x="-10%" y="-10%" width="120%" height="120%">
  <feConvolveMatrix order="3"
    kernelMatrix="0 -1 0
                  -1 5 -1
                  0 -1 0" />
</filter>
```

**Emboss:**
```xml
<filter id="emboss2" x="-10%" y="-10%" width="120%" height="120%">
  <feConvolveMatrix order="3"
    kernelMatrix="-2 -1 0
                  -1 1 1
                  0 1 2" />
</filter>
```

Kernel sum should normalize to 1.0 for brightness preservation (sharpen = `0+(-1)+0+(-1)+5+(-1)+0+(-1)+0 = 1`). Deviations brighten or darken.

---

## `feMorphology` — outline thickening and eroding

Expand (`operator="dilate"`) or contract (`operator="erode"`) the shape. Used for halo outlines, ink-spread, thinning.

**Thick neon outline:**
```xml
<filter id="thickOutline" x="-50%" y="-50%" width="200%" height="200%">
  <feMorphology operator="dilate" radius="2" in="SourceGraphic" result="expanded" />
  <feFlood flood-color="#00e5a0" />
  <feComposite in2="expanded" operator="in" result="outline" />
  <feMerge>
    <feMergeNode in="outline" />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

Apply to text or icons — they gain a glow-colored halo outline without the softness of a blur-glow.

**Thinning text (erosion):**
```xml
<filter id="thin">
  <feMorphology operator="erode" radius="0.5" />
</filter>
```

Use erode carefully; radius >1 can erase small text entirely.

---

## `feDisplacementMap` — warp and distort

Warp one image using another as a displacement map. Combined with `feTurbulence`, produces organic wobbles, watery distortions, smoke dissolve.

**Watery wobble:**
```xml
<filter id="watery" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="turbulence" baseFrequency="0.015" numOctaves="2" result="turb">
    <animate attributeName="baseFrequency" values="0.015;0.025;0.015" dur="6s" repeatCount="indefinite" />
  </feTurbulence>
  <feDisplacementMap in="SourceGraphic" in2="turb" scale="8" />
</filter>
```

**Dissolve/smoke effect (static):**
```xml
<filter id="dissolve" x="-20%" y="-20%" width="140%" height="140%">
  <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="3" result="noise" />
  <feDisplacementMap in="SourceGraphic" in2="noise" scale="25" />
</filter>
```

Increase `scale` for more distortion; at `scale > 30` shapes become unrecognizable.

---

## `feColorMatrix` — full color control

Matrix transform on RGBA. Enables duotone, hue rotation, saturation, invert, and channel-swap tricks.

**Grayscale:**
```xml
<filter id="grayscale">
  <feColorMatrix type="matrix"
    values="0.33 0.33 0.33 0 0
            0.33 0.33 0.33 0 0
            0.33 0.33 0.33 0 0
            0 0 0 1 0" />
</filter>
```

**Hue rotation (animated rainbow):**
```xml
<filter id="hueSpin">
  <feColorMatrix type="hueRotate" values="0">
    <animate attributeName="values" from="0" to="360" dur="6s" repeatCount="indefinite" />
  </feColorMatrix>
</filter>
```

**Sepia:**
```xml
<filter id="sepia">
  <feColorMatrix type="matrix"
    values="0.393 0.769 0.189 0 0
            0.349 0.686 0.168 0 0
            0.272 0.534 0.131 0 0
            0 0 0 1 0" />
</filter>
```

**Invert (negative):**
```xml
<filter id="invert">
  <feColorMatrix type="matrix"
    values="-1 0 0 0 1
            0 -1 0 0 1
            0 0 -1 0 1
            0 0 0 1 0" />
</filter>
```

**Saturation boost (1.5x):**
```xml
<filter id="vivid">
  <feColorMatrix type="saturate" values="1.5" />
</filter>
```

**Channel isolation (for chromatic aberration, duotone):** use `type="matrix"` and zero-out channels you don't want. See the chromatic-aberration recipe above for an example.

---

## `feComponentTransfer` — per-channel curves

Like Photoshop's curves tool. Apply non-linear functions to R, G, B, A channels independently.

**Gamma correction / brightness:**
```xml
<filter id="brighten">
  <feComponentTransfer>
    <feFuncR type="gamma" amplitude="1" exponent="0.7" offset="0" />
    <feFuncG type="gamma" amplitude="1" exponent="0.7" offset="0" />
    <feFuncB type="gamma" amplitude="1" exponent="0.7" offset="0" />
  </feComponentTransfer>
</filter>
```

`exponent < 1` brightens, `> 1` darkens. `amplitude` scales the output.

**Posterize (step quantization):**
```xml
<filter id="posterize">
  <feComponentTransfer>
    <feFuncR type="discrete" tableValues="0 0.33 0.66 1" />
    <feFuncG type="discrete" tableValues="0 0.33 0.66 1" />
    <feFuncB type="discrete" tableValues="0 0.33 0.66 1" />
  </feComponentTransfer>
</filter>
```

Four values per channel = four bands. Great for graphic/poster aesthetics.

---

## `feTurbulence` — procedural noise

The source of all organic, non-geometric texture in SVG. Two types:

- `type="turbulence"` — higher-frequency noise, feels like water/flames
- `type="fractalNoise"` — lower-frequency, feels like clouds/marble/paper grain

**Clouds:**
```xml
<filter id="clouds" x="0%" y="0%" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.01" numOctaves="3" seed="1" />
</filter>
```

**Paper grain overlay:**
```xml
<filter id="paper">
  <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" />
  <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.1 0" />
  <feComposite in2="SourceGraphic" operator="in" />
</filter>
```

`baseFrequency` controls scale — higher = finer grain. `numOctaves` controls complexity. `seed` lets you pick a specific pattern; animate seed for moving noise.

**Animated fire/water:**
```xml
<feTurbulence baseFrequency="0.02" numOctaves="2">
  <animate attributeName="baseFrequency" values="0.02;0.05;0.02" dur="4s" repeatCount="indefinite" />
</feTurbulence>
```

---

## `feSpecularLighting` / `feDiffuseLighting` — fake 3D

Simulates surface lighting. Produces metallic, embossed, liquid, and chrome effects.

**Brushed metal:**
```xml
<filter id="metal" x="-20%" y="-20%" width="140%" height="140%">
  <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" seed="1" result="noise" />
  <feDiffuseLighting in="noise" surfaceScale="3" diffuseConstant="1" lighting-color="#ccc">
    <feDistantLight azimuth="45" elevation="60" />
  </feDiffuseLighting>
  <feComposite in2="SourceAlpha" operator="in" />
</filter>
```

**Chrome/reflective:**
```xml
<filter id="chrome" x="-20%" y="-20%" width="140%" height="140%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="2" result="blur" />
  <feSpecularLighting in="blur" surfaceScale="8" specularConstant="1.5"
                      specularExponent="30" lighting-color="#fff" result="spec">
    <fePointLight x="-100" y="-200" z="300" />
  </feSpecularLighting>
  <feComposite in="spec" in2="SourceAlpha" operator="in" />
  <feMerge>
    <feMergeNode in="SourceGraphic" />
    <feMergeNode />
  </feMerge>
</filter>
```

Light types:
- `<feDistantLight azimuth="" elevation="">` — parallel rays (sun)
- `<fePointLight x="" y="" z="">` — point source (bulb)
- `<feSpotLight x="" y="" z="" pointsAtX="" ...>` — directional cone

Animate light position for moving reflections (cinematic chrome spin).

---

## `feBlend` — blend modes

Like Photoshop layer blend modes. Combines two inputs via a math operation.

```xml
<filter id="multiply">
  <feFlood flood-color="#ff0080" result="color" />
  <feBlend in="SourceGraphic" in2="color" mode="multiply" />
</filter>
```

Modes: `normal | multiply | screen | darken | lighten`. Limited set vs CSS — no `overlay`, `soft-light`, etc. For more sophisticated compositing, chain `feComposite` + `feColorMatrix`.

---

## Filter primitive pipeline — reading them right

Understanding `in=`, `in2=`, `result=` is the key to composing complex filters.

- Every primitive optionally names its output with `result="x"`
- Every primitive optionally reads an input with `in="y"` (and `in2=` for two-input primitives)
- Special input names: `SourceGraphic` (the element being filtered), `SourceAlpha` (its alpha only), `BackgroundImage` (rendered behind), `BackgroundAlpha`

**Mental model:** a filter is a pipeline. Each primitive reads a named input, does work, and writes a named output. The final output of the filter is the result of the LAST primitive, unless explicitly merged.

Example read as a pipeline:
```xml
<filter id="example" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="blur" />
  <feOffset in="blur" dx="2" dy="4" result="offsetblur" />
  <feFlood flood-color="#000" flood-opacity="0.4" result="color" />
  <feComposite in="color" in2="offsetblur" operator="in" result="shadow" />
  <feMerge>
    <feMergeNode in="shadow" />
    <feMergeNode in="SourceGraphic" />
  </feMerge>
</filter>
```

Pipeline:
1. Blur the element's alpha → `blur`
2. Offset the blur → `offsetblur`
3. Create a black flood → `color`
4. Intersect black with offsetblur = colored shadow → `shadow`
5. Merge shadow + original graphic on top

---

## Performance reminder

Filters are THE most expensive thing in SVG. Rules:

- One filter per composition is ideal; stack primitives inside.
- Filters on animated groups re-render every frame.
- `feGaussianBlur` with `stdDeviation > 10` costs proportionally more.
- `feTurbulence` is surprisingly cheap (it's procedural, not per-pixel sampling).
- `feConvolveMatrix` with `order="5"` or larger is expensive.

Budget: ≤3 filtered elements in a typical SVG. More than that, consolidate into a shared filter on a parent group.
