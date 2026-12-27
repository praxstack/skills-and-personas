# Gradients and Patterns

## Linear gradient

```xml
<defs>
  <linearGradient id="bgGrad" x1="0%" y1="0%" x2="0%" y2="100%">
    <stop offset="0%" stop-color="#0a0d12" />
    <stop offset="100%" stop-color="#05070a" />
  </linearGradient>
</defs>

<rect width="100%" height="100%" fill="url(#bgGrad)" />
```

`x1,y1,x2,y2` define the gradient direction. Common directions:
- Top→bottom: `x1="0%" y1="0%" x2="0%" y2="100%"`
- Left→right: `x1="0%" y1="0%" x2="100%" y2="0%"`
- Diagonal TL→BR: `x1="0%" y1="0%" x2="100%" y2="100%"`
- 45° via degrees: SVG doesn't support `deg` directly — calculate x/y from sin/cos

`gradientUnits="userSpaceOnUse"` — coordinates in actual SVG units (use for fixed-direction gradients regardless of element size).
`gradientUnits="objectBoundingBox"` (default) — coordinates as 0-100% of the element.

## Multi-stop gradient

```xml
<linearGradient id="brandGrad" x1="0%" y1="0%" x2="100%" y2="0%">
  <stop offset="0%" stop-color="#00e5a0" />
  <stop offset="50%" stop-color="#58a6ff" />
  <stop offset="100%" stop-color="#00e5a0" />
</linearGradient>
```

## Stops with opacity

```xml
<stop offset="0%" stop-color="#000" stop-opacity="0" />
<stop offset="100%" stop-color="#000" stop-opacity="0.7" />
```

Use this for fade-out edges, vignettes, or feathered overlays.

## Radial gradient

```xml
<radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">
  <stop offset="0%" stop-color="#58a6ff" stop-opacity="0.4" />
  <stop offset="60%" stop-color="#00e5a0" stop-opacity="0.1" />
  <stop offset="100%" stop-color="#0d1117" stop-opacity="0" />
</radialGradient>

<circle cx="600" cy="300" r="400" fill="url(#coreGlow)" />
```

`cx,cy` = center, `r` = radius. `fx,fy` = focal point (offset from center for asymmetric gradient).

## Pattern: scanlines (CRT effect)

```xml
<pattern id="scanlines" width="4" height="4" patternUnits="userSpaceOnUse">
  <rect width="4" height="1" fill="#ffffff" opacity="0.03" />
</pattern>

<rect width="100%" height="100%" fill="url(#scanlines)" pointer-events="none" />
```

## Pattern: tech grid (blueprint / grid background)

```xml
<pattern id="techGrid" width="40" height="40" patternUnits="userSpaceOnUse">
  <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#58a6ff" stroke-width="1" stroke-opacity="0.05" />
  <circle cx="40" cy="40" r="1" fill="#00e5a0" opacity="0.3" />
</pattern>

<rect width="100%" height="100%" fill="url(#techGrid)" />
```

For a denser grid, also add cross lines:
```xml
<pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
  <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#fff" stroke-width="0.5" stroke-opacity="0.05" />
</pattern>
```

## Pattern: dots

```xml
<pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse">
  <circle cx="10" cy="10" r="1.5" fill="#00e5a0" opacity="0.3" />
</pattern>
```

## Pattern: diagonal stripes

```xml
<pattern id="stripes" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <rect width="5" height="10" fill="#58a6ff" opacity="0.1" />
</pattern>
```

`patternTransform="rotate(45)"` rotates the entire pattern; very useful for diagonal effects.

## Pattern: hexagon honeycomb

```xml
<pattern id="hex" x="0" y="0" width="50" height="43.3" patternUnits="userSpaceOnUse">
  <polygon points="25,0 50,14.43 50,28.87 25,43.3 0,28.87 0,14.43"
           fill="none" stroke="#58a6ff" stroke-width="0.5" opacity="0.2" />
</pattern>
```

(43.3 ≈ 25 × √3, the height of a hexagon with side 25.)

## Pattern: circuit board (dashed grid + nodes)

```xml
<pattern id="circuit" width="60" height="60" patternUnits="userSpaceOnUse">
  <path d="M 0 30 L 30 30 L 30 0" fill="none" stroke="#00e5a0" stroke-width="0.5" opacity="0.3" stroke-dasharray="2 2" />
  <circle cx="30" cy="30" r="2" fill="#00e5a0" opacity="0.6" />
</pattern>
```

## Stop animation tricks

Animate stops to create moving gradients:

```xml
<linearGradient id="movingGrad">
  <stop offset="0%" stop-color="#00e5a0">
    <animate attributeName="stop-color" values="#00e5a0;#58a6ff;#00e5a0" dur="4s" repeatCount="indefinite" />
  </stop>
  <stop offset="100%" stop-color="#58a6ff">
    <animate attributeName="stop-color" values="#58a6ff;#00e5a0;#58a6ff" dur="4s" repeatCount="indefinite" />
  </stop>
</linearGradient>
```

## Conic gradient (not native SVG)

SVG doesn't natively support conic gradients. Workarounds:
1. Use multiple `<path>` slices with different colors
2. Embed CSS via `<foreignObject>` (renders inline HTML inside SVG; works in browsers, doesn't work on GitHub)
3. Pre-bake a conic gradient as an SVG pattern with rotated stripes (approximation)

For GitHub READMEs, use a multi-stop linear or radial gradient instead.

## Layering gradients

For depth, layer multiple semi-transparent gradients:

```xml
<rect width="100%" height="100%" fill="url(#baseDarkGrad)" />
<rect width="100%" height="100%" fill="url(#radialGlow)" />
<rect width="100%" height="100%" fill="url(#scanlines)" pointer-events="none" />
<rect width="100%" height="100%" fill="url(#vignette)" pointer-events="none" />
```

This is how the user's reference SVGs achieve their depth — multiple stacked layers, not one fancy gradient.
