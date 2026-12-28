# Aesthetic Presets

Each preset is a complete theme token set. When user picks an aesthetic, lock in these tokens and use them consistently throughout the SVG.

## Index

1. [Cyberpunk Terminal](#1-cyberpunk-terminal) — the user's signature style
2. [Neon Noir](#2-neon-noir) — darker, moodier, rain-on-pavement
3. [Glassmorphism](#3-glassmorphism) — frosted glass, soft pastels
4. [Brutalist](#4-brutalist) — raw, harsh, intentional ugliness
5. [Blueprint / Schematic](#5-blueprint--schematic) — technical drawing
6. [Paper Cutout](#6-paper-cutout) — layered paper, soft shadows
7. [Hand-drawn / Excalidraw](#7-hand-drawn--excalidraw) — sketchy, casual
8. [Holographic / Vaporwave](#8-holographic--vaporwave) — iridescent, retro-futurist
9. [Retro CRT / Phosphor](#9-retro-crt--phosphor) — green-on-black computer
10. [Minimal Monochrome](#10-minimal-monochrome) — restrained, sophisticated
11. [Cyberdeck / Industrial](#11-cyberdeck--industrial) — Severance-meets-techwear
12. [Editorial / Magazine](#12-editorial--magazine) — print-quality typography

---

## 1. Cyberpunk Terminal

The aesthetic of the user's reference SVGs. Dark background, neon accents, monospace text, terminal motifs.

**Tokens:**
```
Background:
  primary:   #0d1117  (GitHub dark)
  deeper:    #0a0d12
  deepest:   #05070a
  surface:   #161b22  (cards, raised panels)
  border:    #21262d
  border-bright: #30363d

Text:
  primary:   #e6edf3
  secondary: #8b949e
  tertiary:  #6e7681
  muted:     #484f58
  comment:   #6e7681

Accents (neon):
  green:  #00e5a0    (primary brand, success, "online")
  blue:   #58a6ff    (secondary, info, links)
  red:    #ff5f57    (close, error, destructive)
  yellow: #febc2e    (minimize, warning)
  green2: #28c840    (maximize, success-alt)

Status (Apple traffic-light):
  red:    #ff5f57
  yellow: #febc2e
  green:  #28c840

Fonts:
  mono:   "SF Mono", "Fira Code", "JetBrains Mono", "Cascadia Code", "Consolas", monospace
  sans:   system-ui, -apple-system, "Segoe UI", sans-serif

Filters:
  always include neonGreen, neonBlue, softGlow, ultraGlow

Animation timing:
  entrance stagger: 0.3s offsets
  default duration: 0.5s
  pulse:            2s
  flicker:          2s with 0.3s child delays
  long rotation:    8-20s
```

**Use when:** GitHub READMEs, dev portfolios, tech dashboards, hacker aesthetic.

---

## 2. Neon Noir

Like cyberpunk-terminal but darker and more atmospheric. Less green, more purple/magenta. Rain. Stars.

**Tokens:**
```
Background:
  primary:   #0a0a14
  deeper:    #050510
  surface:   #14141f

Text:
  primary:   #e6e6f0
  secondary: #8b8b9e
  ghosted:   #44445a

Accents:
  magenta: #ff0080
  cyan:    #00ffff
  purple:  #b794f4
  pink:    #f687b3

Filters: heavy ultraGlow, chromatic aberration on focal text

Mood: rainy, lonely, futuristic. Use radial gradient bg + scattered light points.
```

---

## 3. Glassmorphism

Frosted glass cards, blurred backgrounds, soft pastels. Note: full glassmorphism needs CSS `backdrop-filter`; SVG approximates it.

**Tokens:**
```
Background:
  Use a colorful gradient or radial blur underneath:
  conic-style multi-stop, e.g.:
    #ff6b9d → #c084fc → #60a5fa → #34d399

Glass panels:
  fill="rgba(255,255,255,0.1)"
  stroke="rgba(255,255,255,0.2)"
  stroke-width="1"
  rx="20"  (more rounded than usual)
  filter="url(#glassBlur)" if doing real backdrop blur

Text:
  primary: #ffffff
  secondary: rgba(255,255,255,0.7)

Effects:
  light noise overlay (feTurbulence at low opacity)
  inner highlight: top-edge linear gradient white→transparent

Mood: airy, modern, premium SaaS.
```

---

## 4. Brutalist

Raw, harsh, no rounded corners, thick black borders, primary colors, intentional asymmetry.

**Tokens:**
```
Background:
  primary: #f5f5f0   (off-white, never pure white)
  alt:     #1a1a1a   (off-black for inverted blocks)

Borders:
  always: #000000
  always: stroke-width="3" or thicker
  never:  rx > 0

Accents (primary palette):
  red:    #ff3333
  yellow: #ffcc00
  blue:   #0066ff
  black:  #000000

Fonts:
  display: "Helvetica Bold", "Arial Black", sans-serif
  body:    "Helvetica", "Arial", sans-serif
  mono:    "Courier New", monospace

Effects:
  hard drop shadows (offset 4-8px, no blur)
  rotated text and elements (3°, 5° tilts)

Mood: anti-design, magazine-cover, statement piece.
```

---

## 5. Blueprint / Schematic

Technical drawing aesthetic — white lines on dark blue, dimension labels, grid, callouts.

**Tokens:**
```
Background:
  primary: #0a4a8c    (blueprint blue) or #14365a
  alt:     #1e5f9f

Lines:
  primary: #ffffff
  secondary: rgba(255,255,255,0.6)

Grid:
  Use techGrid pattern at low opacity (0.1-0.2)

Text:
  family: "Courier New", monospace (technical feel)
  size:   small, lots of labels

Effects:
  dashed lines for hidden geometry: stroke-dasharray="4 2"
  arrow markers for dimensions
  subtle paper texture via feTurbulence

Mood: engineering doc, architectural plan.
```

---

## 6. Paper Cutout

Stacked paper layers with soft shadows. Warm, friendly, editorial.

**Tokens:**
```
Background:
  primary: #faf6f0   (warm off-white)
  alt:     #f5ede1

Paper layers (warm palette):
  cream:   #fff9ed
  peach:   #ffd6b8
  coral:   #ff8a65
  navy:    #2a3f5f
  forest:  #4a7c59

Shadows:
  soft, large radius:
  filter: feDropShadow with stdDeviation="6", dx="0", dy="4", flood-opacity="0.15"

Text:
  serif primary:  "Georgia", "Cambria", serif
  display:        "Playfair Display", serif

Effects:
  no harsh lines; everything is layered shapes
  slight rotations (1-2°)
  organic shapes via path curves

Mood: editorial, friendly, premium print.
```

---

## 7. Hand-drawn / Excalidraw

Sketchy, casual, conference-whiteboard feel.

**Tokens:**
```
Background: #ffffff or #fafaf5

Stroke style:
  stroke-width: 2-3
  stroke-linecap: round
  stroke-linejoin: round
  filter: feTurbulence + feDisplacementMap (scale 1-2) for hand-drawn wobble

Colors (limited muted palette):
  black:  #1e1e1e
  red:    #e03131
  green:  #2f9e44
  blue:   #1971c2
  yellow: #f08c00
  pink:   #d6336c

Fonts:
  "Caveat", "Indie Flower", "Patrick Hand", cursive (or import)
  fallback: "Comic Sans MS", cursive

Effects:
  rough fills (slightly translucent over hand-drawn outline)
  hand-drawn arrows with imperfect curves

Mood: workshop, brainstorm, low-stakes.
```

To make a clean SVG look hand-drawn, apply this filter to all paths:
```xml
<filter id="rough">
  <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" />
  <feDisplacementMap in="SourceGraphic" scale="2" />
</filter>
```

---

## 8. Holographic / Vaporwave

Iridescent, retro-futurist, 80s-meets-future. Pink/cyan/purple gradients, grid floors, sun.

**Tokens:**
```
Background:
  Vertical gradient: #ff006e (top) → #8338ec → #3a86ff (bottom)
  Or sunset: #fb5607 → #ff006e → #8338ec

Accents:
  hotpink:  #ff10f0
  cyan:     #00f5ff
  purple:   #9d4edd
  yellow:   #ffd60a
  white-glow: #ffffff

Effects:
  Heavy chromatic aberration on text
  Holographic shimmer on focal elements
  Grid floor (perspective lines converging to horizon)
  Pixelated dithered transitions
  Retro CRT scanlines

Fonts:
  display: "Major Mono Display", "Press Start 2P", monospace
  body:    "VT323", monospace
```

---

## 9. Retro CRT / Phosphor

Classic green-screen terminal, phosphor glow, scanlines, character-cell typography.

**Tokens:**
```
Background:
  primary: #001100   (dark CRT green)
  alt:     #000000

Phosphor:
  bright:  #00ff00
  dim:     #008800
  burn:    #aaff00 (highlight)

Effects:
  heavy neonGreen filter on all text (stdDeviation 4-6)
  scanline overlay (3px stripes at 0.1 opacity)
  vignette
  rolling scanline animation
  text flicker (subtle opacity oscillation)

Fonts:
  "VT323", "Press Start 2P", "IBM Plex Mono", monospace
  letter-spacing: 1-2 for that monitor feel

Mood: 1980s mainframe, hacking sequence.
```

---

## 10. Minimal Monochrome

Restrained, sophisticated, one accent color, generous whitespace.

**Tokens:**
```
Background:
  primary: #ffffff   or #fafafa
  alt:     #1a1a1a

Text:
  primary:   #1a1a1a    on light (or #fafafa on dark)
  secondary: #666666    on light (or #999999 on dark)
  tertiary:  #999999

Accent: pick ONE
  e.g. #ff3030 (red), #0066ff (blue), #ffd60a (yellow)

Borders:
  hairline: stroke-width="0.5" or "1"
  color:    #e5e5e5 (on light) / #2a2a2a (on dark)

Fonts:
  display: "Inter", "Helvetica Neue", sans-serif
  weights: 300 (thin), 700 (bold) — skip 400/500 for tension

Effects:
  no shadows
  no gradients on focal elements
  one or two carefully placed accents
  whitespace IS the design

Mood: Apple keynote slide, design-studio portfolio.
```

---

## 11. Cyberdeck / Industrial

Severance/Apple-Silicon meets industrial machinery. Hard edges, technical labels, exposed components.

**Tokens:**
```
Background:
  primary: #2a2a2a
  panel:   #383838
  recess:  #1a1a1a

Metals:
  brushed: linear gradient #4a4a4a → #5a5a5a → #4a4a4a (vertical)
  highlight: #6a6a6a
  shadow:    #2a2a2a

Accents:
  caution-yellow: #ffb000 (warnings, primary indicator)
  cool-amber:     #ff6b00 (secondary)
  status-green:   #00ff7f
  status-red:     #ff3030

Text:
  family: "Roboto Mono", monospace
  small, lots of technical labels (e.g., "PWR-001", "BUS-A", "CH-3")

Effects:
  embossed bevels on panels
  rivets / screw heads as small circles
  warning stripes (yellow/black diagonals)
  status LED dots with glow

Mood: industrial control panel, NASA console, retro-future hardware.
```

---

## 12. Editorial / Magazine

Print-quality, large headlines, mixed serif/sans, structured grid.

**Tokens:**
```
Background:
  primary: #ffffff
  alt:     #f8f5f0   (cream)
  contrast: #1a1a1a

Text:
  display:    "Playfair Display", "Didot", "Bodoni", serif
  body:       "Inter", "Helvetica", sans-serif
  caption:    "Inter", small caps, letter-spacing 2

Sizes (dramatic hierarchy):
  display:   72-120px
  headline:  36-48px
  body:      14-16px
  caption:   10-12px

Accent:
  classic editorial red: #cc0000
  or one bold color per piece

Effects:
  no glows, no gradients on focal elements
  drop caps, pull quotes
  vertical rule separators
  grid-based layout

Mood: New York Times, The New Yorker, Bloomberg Businessweek.
```

---

## Picking an aesthetic

Match to context:

| Context | First-pick aesthetic |
|---|---|
| GitHub README, dev portfolio | Cyberpunk Terminal (1) |
| Tech dashboard / SaaS marketing | Glassmorphism (3) or Cyberpunk Terminal (1) |
| Personal blog header | Editorial (12) or Paper Cutout (6) |
| Conference talk slides | Minimal Monochrome (10) or Brutalist (4) |
| Game / app branding | Holographic (8) or Cyberdeck (11) |
| Documentation diagrams | Blueprint (5) or Hand-drawn (7) |
| Award / certificate | Editorial (12) with gold accent |
| Hacker/security project | Retro CRT (9) or Cyberpunk Terminal (1) |

When in doubt, ask the user. Do not default to "modern minimalist" — that's the LLM autopilot.
