# Composition Patterns

Reusable layouts that work. Pick one as a starting structure, customize content/aesthetic.

## Table of contents

- [Terminal / CLI window card](#terminal-card)
- [Dashboard with project cards](#dashboard)
- [Hero with metrics row](#hero-metrics)
- [Award / certificate / trophy card](#award-card)
- [Data viz: stat block](#stat-block)
- [Activity strip / timeline](#activity-strip)
- [Tech-stack badge cluster](#badge-cluster)
- [Architecture diagram](#architecture-diagram)
- [Section divider strip](#divider)
- [Cyberpunk profile banner](#profile-banner)

---

## Terminal card

The signature cyberpunk-tech aesthetic. Window chrome (traffic lights, title), dark body, monospace text, neon accent.

**Structure:**
```
+--------------------------------------------------------+
| ●●●  user@host: ~/path                  [TITLEBAR]    |  ← 45px tall
+--------------------------------------------------------+
|                                                        |
|  $ command --flag                       [COMMAND]      |  ← typewriter
|  > output line 1                        [OUTPUT]       |
|                                                        |
|  +------------------+ +------------------+             |
|  | content panel    | | content panel    |  [PANELS]   |
|  +------------------+ +------------------+             |
|                                                        |
+--------------------------------------------------------+
```

**Skeleton:**
```xml
<svg viewBox="0 0 1100 440">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0a0d12" />
      <stop offset="100%" stop-color="#05070a" />
    </linearGradient>
    <filter id="neonGreen" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" result="blur" />
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="reveal">
      <rect x="0" y="0" height="40" width="0">
        <animate attributeName="width" from="0" to="800" dur="0.8s" begin="0.5s" fill="freeze" />
      </rect>
    </clipPath>
  </defs>

  <rect width="100%" height="100%" fill="url(#bgGrad)" />

  <!-- Window frame -->
  <rect width="1100" height="440" rx="16" fill="#0d1117" stroke="#21262d" stroke-width="2" />

  <!-- Title bar -->
  <rect width="1100" height="45" rx="16" fill="#161b22" />
  <rect y="25" width="1100" height="20" fill="#161b22" /><!-- masks bottom corners -->
  <line x1="0" y1="45" x2="1100" y2="45" stroke="#30363d" />

  <!-- Traffic lights -->
  <g transform="translate(25, 22)">
    <circle cx="0" cy="0" r="7" fill="#ff5f57" />
    <circle cx="25" cy="0" r="7" fill="#febc2e" />
    <circle cx="50" cy="0" r="7" fill="#28c840" />
  </g>

  <!-- Title -->
  <text x="550" y="28" text-anchor="middle"
        font-family="monospace" font-size="14" fill="#8b949e" font-weight="bold">
    user@host: ~/projects
  </text>

  <!-- Command line (typewriter reveal) -->
  <g transform="translate(40, 80)">
    <g clip-path="url(#reveal)">
      <text y="20" font-family="monospace" font-size="20" fill="#00e5a0" filter="url(#neonGreen)">
        $ <tspan fill="#e6edf3">your command here</tspan>
      </text>
    </g>
  </g>

  <!-- Body content goes here -->
</svg>
```

**Variants:**
- Light theme: swap `#0d1117`→`#f6f8fa`, `#e6edf3`→`#24292f`, neon colors stay
- macOS-style: traffic lights with tighter spacing (×=20), title-bar gradient
- Linux-style: minimize/maximize/close buttons as text glyphs `[ — ◻ ✕ ]`

---

## Dashboard

Multiple stacked panels — the user's `featuredProjects` SVG aesthetic.

**Structure:**
```
+--------------------------------------------------------+
| TERMINAL TITLEBAR                                      |
+--------------------------------------------------------+
| $ command preamble                                     |
| > status line                                          |
|                                                        |
| ┌──────────────────────────────────────────────────┐  |
| │ [ PROJECT 1 ]                                    │  |
| │ Description text                                 │  |
| │ [stat] [stat]   [tech badges]   [side viz]       │  |
| └──────────────────────────────────────────────────┘  |
|                                                        |
| ┌──────────────────────────────────────────────────┐  |
| │ [ PROJECT 2 ]                          (different│  |
| │ Description                            color)    │  |
| │ [stats]      [tech badges]      [side viz]       │  |
| └──────────────────────────────────────────────────┘  |
|                                                        |
| FOOTER STATUS LINE                                     |
+--------------------------------------------------------+
```

**Inner panel pattern** (each project card):
```xml
<g transform="translate(0, 100)">
  <g opacity="0">
    <!-- entrance animation -->
    <animate attributeName="opacity" from="0" to="1" dur="0.5s" begin="1.5s" fill="freeze" />
    <animateTransform attributeName="transform" type="translate" from="0,20" to="0,0"
                      dur="0.5s" begin="1.5s" fill="freeze" />

    <!-- card body -->
    <rect width="1020" height="280" rx="12" fill="#161b22" stroke="#21262d" />

    <!-- header strip with accent color -->
    <path d="M 0 10 Q 0 0 10 0 L 1010 0 Q 1020 0 1020 10 L 1020 40 L 0 40 Z"
          fill="#00e5a0" opacity="0.05" />
    <line x1="0" y1="40" x2="1020" y2="40" stroke="#00e5a0" stroke-opacity="0.2" />

    <!-- title -->
    <text x="30" y="27" font-family="monospace" font-size="18" font-weight="900"
          fill="#00e5a0" filter="url(#neonGreen)">
      [ PROJECT: NAME ]
    </text>

    <!-- description -->
    <text x="30" y="75" font-family="sans-serif" font-size="16" fill="#e6edf3" font-weight="bold">
      Bold one-liner description.
    </text>
    <text x="30" y="100" font-family="sans-serif" font-size="14" fill="#8b949e">
      Secondary detail line.
    </text>

    <!-- stat boxes -->
    <g transform="translate(30, 130)">
      <rect width="120" height="45" rx="4" fill="#0d1117" stroke="#21262d" />
      <text x="10" y="18" font-family="monospace" font-size="10" fill="#8b949e">METRIC_NAME</text>
      <text x="10" y="36" font-family="monospace" font-size="16" fill="#00e5a0" font-weight="bold">VALUE</text>
    </g>

    <!-- tech badges -->
    <g transform="translate(30, 200)" font-family="monospace" font-size="11" font-weight="bold">
      <rect width="80" height="24" rx="12" fill="#339933" opacity="0.1" stroke="#339933" />
      <text x="40" y="16" text-anchor="middle" fill="#339933">NODE.JS</text>
      <!-- repeat for more badges with x offsets -->
    </g>

    <!-- side visual -->
    <g transform="translate(750, 140)">
      <rect x="-100" y="-80" width="300" height="180" fill="#0d1117" rx="8" stroke="#21262d" />
      <!-- panel-specific visual element here -->
    </g>
  </g>
</g>
```

---

## Hero with metrics

Large title centered, supporting tagline, row of stat blocks below.

**Structure:**
```
                          YOUR NAME

         const role = ["Engineer", "Architect"];

         ╔══════╦══════╦══════╦══════╗
         ║  N1  ║  N2  ║  N3  ║  N4  ║
         ║ LABEL║ LABEL║ LABEL║ LABEL║
         ╚══════╩══════╩══════╩══════╝
```

**Skeleton:**
```xml
<svg viewBox="0 0 1200 600">
  <defs><!-- bg, grid, glow filters --></defs>

  <!-- Decorative orbital rings on left/right -->
  <g transform="translate(150, 300)"><!-- rotating rings --></g>
  <g transform="translate(1050, 300)"><!-- rotating rings --></g>

  <!-- Hero title -->
  <text x="600" y="270" text-anchor="middle"
        font-family="system-ui" font-size="52" font-weight="900"
        fill="#ffffff" letter-spacing="6" filter="url(#mildGlow)">
    NAME OR TITLE
  </text>

  <!-- Code-style subtitle in a framed box -->
  <rect x="150" y="320" width="900" height="60" rx="8"
        fill="#0d1117" stroke="#58a6ff" stroke-width="1" opacity="0.8" />
  <text x="600" y="357" text-anchor="middle"
        font-family="monospace" font-size="20" fill="#e6edf3">
    <tspan fill="#58a6ff">const</tspan> role = [ <tspan fill="#00e5a0">"value"</tspan> ];
  </text>

  <!-- Metrics row -->
  <g transform="translate(150, 440)">
    <g><!-- stat 1 --></g>
    <g transform="translate(220, 0)"><!-- stat 2 --></g>
    <g transform="translate(440, 0)"><!-- stat 3 --></g>
    <g transform="translate(660, 0)"><!-- stat 4 --></g>
  </g>
</svg>
```

---

## Award card

Trophy SVG (or icon) on left, citation text on right, gold accent bar, sparkle particles.

See `examples/trophy-award.svg` for full implementation. Key beats:
- Gold gradient on trophy
- Animated shimmer line across trophy face
- Sparkle particles around trophy (stagger durations)
- Floating motion (3s ease-in-out infinite)
- Citation text with metric tiles below
- Date badge / "RECOGNITION // YEAR" tag

---

## Stat block

Single metric, large value, label, optional sparkline or change indicator.

```xml
<g transform="translate(0, 0)">
  <rect width="180" height="100" rx="8" fill="#0d1117" stroke="#21262d" />

  <!-- label -->
  <text x="20" y="30" font-family="monospace" font-size="11" fill="#8b949e" letter-spacing="2">
    DEPLOY_FREQUENCY
  </text>

  <!-- value -->
  <text x="20" y="65" font-family="monospace" font-size="28" font-weight="900"
        fill="#00e5a0" filter="url(#neonGreen)">
    47×
  </text>

  <!-- delta -->
  <text x="20" y="85" font-family="monospace" font-size="11" fill="#28c840">
    ↑ 23% vs last quarter
  </text>
</g>
```

---

## Activity strip

GitHub-contribution-graph style — small squares in a grid, varying intensity.

For a programmatic activity strip, generate the SVG from data via a script (see user's snake-style activity SVG). For static decoration:

```xml
<g transform="translate(20, 20)">
  <!-- 7 rows × N columns of 12×12 cells with 2px gap -->
  <rect x="0"  y="0"  width="12" height="12" rx="2" fill="#161b22" />
  <rect x="0"  y="14" width="12" height="12" rx="2" fill="#0e4429" />  <!-- low -->
  <rect x="0"  y="28" width="12" height="12" rx="2" fill="#006d32" />  <!-- mid -->
  <rect x="14" y="0"  width="12" height="12" rx="2" fill="#26a641" />  <!-- high -->
  <rect x="14" y="14" width="12" height="12" rx="2" fill="#39d353" />  <!-- max -->
  <!-- ... pattern continues -->
</g>
```

GitHub's contribution palette:
- Empty: `#161b22` (dark) / `#ebedf0` (light)
- Tier 1: `#0e4429` / `#9be9a8`
- Tier 2: `#006d32` / `#40c463`
- Tier 3: `#26a641` / `#30a14e`
- Tier 4: `#39d353` / `#216e39`

---

## Badge cluster

Pill-shaped tech badges in a row.

```xml
<g transform="translate(30, 200)" font-family="monospace" font-size="11" font-weight="bold">
  <rect width="80" height="24" rx="12" fill="#339933" opacity="0.1" stroke="#339933" />
  <text x="40" y="16" text-anchor="middle" fill="#339933">NODE.JS</text>

  <rect x="90" width="80" height="24" rx="12" fill="#e6edf3" opacity="0.1" stroke="#e6edf3" />
  <text x="130" y="16" text-anchor="middle" fill="#e6edf3">EXPRESS</text>

  <rect x="180" width="80" height="24" rx="12" fill="#2496ED" opacity="0.1" stroke="#2496ED" />
  <text x="220" y="16" text-anchor="middle" fill="#2496ED">DOCKER</text>
</g>
```

**Brand colors for common tech (use as fill+stroke at low opacity for pill background):**
- Node.js: `#339933` / JavaScript: `#F7DF1E` / TypeScript: `#3178C6`
- Python: `#3776AB` / Java: `#007396` / Go: `#00ADD8` / Rust: `#000000`
- React: `#61DAFB` / Vue: `#4FC08D` / Svelte: `#FF3E00` / Angular: `#DD0031`
- AWS: `#FF9900` / GCP: `#4285F4` / Azure: `#0078D4`
- Docker: `#2496ED` / Kubernetes: `#326CE5` / Terraform: `#7B42BC`
- PostgreSQL: `#4169E1` / MongoDB: `#47A248` / Redis: `#DC382D`
- Vite: `#646CFF` / Next.js: `#000000` / Tailwind: `#06B6D4`

---

## Architecture diagram

Boxes connected by arrows, labeled. Use `<defs>` for arrowhead markers.

```xml
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="8" markerHeight="8" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 Z" fill="#58a6ff" />
  </marker>
</defs>

<!-- Service box -->
<g>
  <rect x="50" y="50" width="200" height="80" rx="8" fill="#161b22" stroke="#58a6ff" stroke-width="2" />
  <text x="150" y="85" text-anchor="middle" font-family="monospace" font-size="14" fill="#e6edf3">API Gateway</text>
  <text x="150" y="105" text-anchor="middle" font-family="monospace" font-size="11" fill="#8b949e">REST + WebSocket</text>
</g>

<!-- Connector -->
<line x1="250" y1="90" x2="400" y2="90"
      stroke="#58a6ff" stroke-width="2" marker-end="url(#arrow)" />

<text x="325" y="80" text-anchor="middle" font-family="monospace" font-size="11" fill="#8b949e">JWT</text>
```

For curved connectors, use `<path>` with quadratic Bezier:
```xml
<path d="M 250 90 Q 325 30 400 90" fill="none" stroke="#58a6ff" stroke-width="2" marker-end="url(#arrow)" />
```

---

## Divider

Animated separator between README sections.

```xml
<svg viewBox="0 0 800 60" width="100%">
  <defs>
    <linearGradient id="laser" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0d1117" stop-opacity="0" />
      <stop offset="50%" stop-color="#00e5a0" stop-opacity="1" />
      <stop offset="100%" stop-color="#0d1117" stop-opacity="0" />
    </linearGradient>
    <filter id="glow"><!-- ... --></filter>
  </defs>

  <path d="M 50 30 L 750 30" stroke="url(#laser)" stroke-width="2" filter="url(#glow)">
    <animate attributeName="opacity" values="0.6;1;0.6" dur="2s" repeatCount="indefinite" />
  </path>

  <!-- Center diamond -->
  <g transform="translate(400, 30)" filter="url(#glow)">
    <rect x="-8" y="-8" width="16" height="16" fill="#0d1117" stroke="#00e5a0" stroke-width="1.5" transform="rotate(45)" />
    <circle r="2" fill="#fff" />
  </g>
</svg>
```

---

## Profile banner

Wide hero (1200×400 typical) for GitHub profile READMEs.

Combines: dark background → grid pattern → core radial glow → orbital decorations on sides → centered name + role string → corner brackets.

See user's reference SVG for the gold-standard implementation. Key elements:
- `viewBox="0 0 1200 600"` (or 400 for shorter)
- Background gradient + tech grid pattern + central radial glow
- Two orbital ring assemblies on left/right (rotating)
- Hero text with letter-spacing 6+ for serious feel
- Subtitle in a code-styled box
- Status indicator: "SYS.v202X.X ONLINE" or similar
- Corner brackets in brand color
- Floating particles for ambient motion
