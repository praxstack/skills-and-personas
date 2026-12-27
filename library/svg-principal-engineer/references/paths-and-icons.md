# Paths and Icons

## The `<path>` element

`<path d="...">` is SVG's most powerful drawing primitive. Every shape, icon, and curve can be expressed as a path.

### Path commands

Capital = absolute coordinates. Lowercase = relative to current point.

| Command | Args | Meaning |
|---|---|---|
| `M x y` | move to | Picks up pen, no draw |
| `L x y` | line to | Straight line |
| `H x` | horizontal | Line to specific x (same y) |
| `V y` | vertical | Line to specific y (same x) |
| `C x1 y1 x2 y2 x y` | cubic Bezier | Two control points + endpoint |
| `S x2 y2 x y` | smooth cubic | Reflects previous control point |
| `Q x1 y1 x y` | quadratic Bezier | One control point + endpoint |
| `T x y` | smooth quadratic | Reflects previous control point |
| `A rx ry rot largeArc sweep x y` | arc | Elliptical arc |
| `Z` (or `z`) | close path | Line back to start |

### Common path examples

**Triangle:**
```xml
<path d="M 50 0 L 100 100 L 0 100 Z" />
```

**Rounded corner box (manual):**
```xml
<path d="M 10 0 L 90 0 Q 100 0 100 10 L 100 90 Q 100 100 90 100 L 10 100 Q 0 100 0 90 L 0 10 Q 0 0 10 0 Z" />
```
(Or just use `<rect rx="10">` — but knowing the path helps when you need partial corners.)

**Heart:**
```xml
<path d="M 50 80 C 0 50 0 10 25 10 C 35 10 45 20 50 30 C 55 20 65 10 75 10 C 100 10 100 50 50 80 Z" />
```

**Star (5-point):**
```xml
<path d="M 50 5 L 61 40 L 95 40 L 67 60 L 78 95 L 50 75 L 22 95 L 33 60 L 5 40 L 39 40 Z" />
```

## Icon library (copy-paste)

All icons here use a 24×24 viewBox unless noted. Style them with `currentColor` so parent's `color` controls fill, or set `fill` directly.

### Checkmark
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <polyline points="20 6 9 17 4 12" />
</svg>
```

### X / Close
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
  <line x1="18" y1="6" x2="6" y2="18" />
  <line x1="6" y1="6" x2="18" y2="18" />
</svg>
```

### Arrow right
```xml
<path d="M 5 12 L 19 12 M 13 6 L 19 12 L 13 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
```

### Arrow up-right
```xml
<path d="M 7 17 L 17 7 M 8 7 L 17 7 L 17 16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
```

### GitHub logo (simplified)
```xml
<path fill="currentColor" d="M 12 2 C 6.477 2 2 6.477 2 12 c 0 4.418 2.865 8.166 6.839 9.489 c 0.5 0.092 0.682 -0.217 0.682 -0.482 c 0 -0.237 -0.009 -0.866 -0.014 -1.7 c -2.782 0.605 -3.369 -1.342 -3.369 -1.342 c -0.454 -1.155 -1.11 -1.462 -1.11 -1.462 c -0.908 -0.62 0.069 -0.608 0.069 -0.608 c 1.003 0.07 1.531 1.03 1.531 1.03 c 0.892 1.529 2.341 1.087 2.91 0.831 c 0.092 -0.646 0.349 -1.086 0.635 -1.337 c -2.22 -0.252 -4.555 -1.11 -4.555 -4.943 c 0 -1.091 0.39 -1.984 1.029 -2.683 c -0.103 -0.253 -0.446 -1.27 0.098 -2.647 c 0 0 0.84 -0.269 2.75 1.025 A 9.564 9.564 0 0 1 12 6.844 c 0.85 0.004 1.705 0.115 2.504 0.337 c 1.909 -1.294 2.747 -1.025 2.747 -1.025 c 0.546 1.377 0.202 2.394 0.1 2.647 c 0.64 0.699 1.028 1.592 1.028 2.683 c 0 3.842 -2.339 4.687 -4.566 4.935 c 0.359 0.309 0.679 0.919 0.679 1.852 c 0 1.336 -0.012 2.415 -0.012 2.743 c 0 0.267 0.18 0.578 0.688 0.48 C 19.138 20.162 22 16.418 22 12 c 0 -5.523 -4.477 -10 -10 -10 z" />
```

### Lock
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <rect x="3" y="11" width="18" height="11" rx="2" ry="2" />
  <path d="M 7 11 V 7 a 5 5 0 0 1 10 0 v 4" />
</svg>
```

### Star (filled)
```xml
<polygon points="12,2 15,9 22,9 17,14 19,21 12,17 5,21 7,14 2,9 9,9" fill="currentColor" />
```

### Heart
```xml
<path fill="currentColor" d="M 12 21 c -1 -1 -8 -7 -8 -13 a 5 5 0 0 1 9 -3 a 5 5 0 0 1 9 3 c 0 6 -7 12 -8 13 z" />
```

### Trophy (used in award compositions)
```xml
<g fill="currentColor">
  <!-- Cup body -->
  <path d="M -25 -40 L -25 -10 Q -25 20 0 30 Q 25 20 25 -10 L 25 -40 Z" />
  <!-- Cup rim -->
  <rect x="-30" y="-45" width="60" height="8" rx="3" />
  <!-- Left handle -->
  <path d="M -25 -30 Q -45 -30 -45 -10 Q -45 10 -25 10" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" />
  <!-- Right handle -->
  <path d="M 25 -30 Q 45 -30 45 -10 Q 45 10 25 10" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" />
  <!-- Stem -->
  <rect x="-5" y="30" width="10" height="15" />
  <!-- Base -->
  <rect x="-20" y="45" width="40" height="8" rx="3" />
</g>
```

### Terminal / monitor
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <rect x="2" y="3" width="20" height="14" rx="2" />
  <path d="M 8 21 h 8 M 12 17 v 4" />
  <polyline points="6 8 10 12 6 16" />  <!-- prompt arrow -->
</svg>
```

### Code / brackets
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <polyline points="16 18 22 12 16 6" />
  <polyline points="8 6 2 12 8 18" />
</svg>
```

### Database
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
  <ellipse cx="12" cy="5" rx="9" ry="3" />
  <path d="M 3 5 V 19 a 9 3 0 0 0 18 0 V 5" />
  <path d="M 3 12 a 9 3 0 0 0 18 0" />
</svg>
```

### Cloud
```xml
<path fill="currentColor" d="M 7 18 a 5 5 0 0 1 0 -10 a 7 7 0 0 1 13 1 a 4 4 0 0 1 -3 9 H 7 z" />
```

### Lightning / Zap
```xml
<polygon points="13 2 3 14 12 14 11 22 21 10 12 10" fill="currentColor" />
```

### Eye / View
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
  <path d="M 1 12 s 4 -8 11 -8 11 8 11 8 -4 8 -11 8 -11 -8 -11 -8 z" />
  <circle cx="12" cy="12" r="3" />
</svg>
```

### Search
```xml
<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
  <circle cx="11" cy="11" r="8" />
  <line x1="21" y1="21" x2="16.65" y2="16.65" />
</svg>
```

## `<textPath>` — text along a curve

```xml
<defs>
  <path id="curvePath" d="M 100 200 Q 300 50 500 200 T 900 200" />
</defs>

<text font-family="monospace" font-size="20" fill="#00e5a0">
  <textPath href="#curvePath">Text bends along this curve, neat for circular logos</textPath>
</text>
```

## Rounding individual corners

`<rect>` with `rx`/`ry` rounds all corners. To round only specific corners, use `<path>`:

```xml
<!-- Rounded top corners only -->
<path d="M 0 10 Q 0 0 10 0 L 90 0 Q 100 0 100 10 L 100 100 L 0 100 Z" />
```

## Path optimization

Keep paths concise:
- Use relative commands (lowercase) when chaining: `M 10 10 l 50 0 l 0 50 l -50 0 z`
- Drop redundant zeros: `M 0 0 L 50 0` not `M 0,0 L 50.0,0.0`
- For perfect circles, use `<circle>` not `<path>` — it's clearer
- For perfect rectangles, use `<rect>` not `<path>`

## When to use `<symbol>` vs path inline

If an icon repeats, define it once in `<defs>` as a `<symbol>` and reference with `<use>`:

```xml
<defs>
  <symbol id="check" viewBox="0 0 24 24">
    <polyline points="20 6 9 17 4 12" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
  </symbol>
</defs>

<use href="#check" x="0" y="0" width="24" height="24" color="#00e5a0" />
<use href="#check" x="40" y="0" width="24" height="24" color="#FFD700" />
```
