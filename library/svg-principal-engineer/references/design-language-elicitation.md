# Design-Language Elicitation

Load this at Phase 1B. This is the most important reference in the skill — it's how you extract the user's taste without imposing your own.

## Core principle

**You are never the source of the design language. The user is.**

Your job in Phase 1B is to ask the right questions in the right order, translate fuzzy human words into concrete tokens, and offer directional probes ONLY when the user is stuck — and always as probes (invitations to refine), never as a menu of presets to pick from.

## Table of contents

- [1. Opening moves — which one to use when](#1-opening-moves--which-one-to-use-when)
- [2. Reference-first elicitation](#2-reference-first-elicitation)
- [3. Probe ladders for stuck users](#3-probe-ladders-for-stuck-users)
- [4. Translating vague words into tokens](#4-translating-vague-words-into-tokens)
- [5. Illustrative token sheets (not defaults)](#5-illustrative-token-sheets-not-defaults)
- [6. Anti-patterns in elicitation](#6-anti-patterns-in-elicitation)

## 1. Opening moves — which one to use when

| User's state | Opening move |
| --- | --- |
| Provided a reference (URL, screenshot, pasted SVG) | **Extract tokens from the reference first, then ask to confirm/evolve.** |
| Described a feeling ("make it feel premium / hackerish / clinical") | Ask for one reference that captures the feeling, OR offer probe ladder. |
| Gave a concrete-sounding style name ("cyberpunk", "brutalist", "neon") | Confirm what THEY mean by it — style names are notoriously overloaded. |
| Totally open ("surprise me") | Probe ladder from top. |
| Brand-constrained (corporate colors, existing design system) | Ask for the brand tokens/guidelines first; only probe for gaps. |

## 2. Reference-first elicitation

When the user pastes a reference:

1. **Inventory what you see** in neutral terms — don't editorialize.
   > "I see: dark charcoal background, thin monospace type, a cyan accent that pulses, rounded-16 container radius, scanline overlay at ~3% opacity, subtle neon glow on headings."

2. **Ask what resonates vs what to change.**
   > "Do you want the new piece to (a) match this closely, (b) keep the palette and motion but restructure the layout, or (c) use this as a loose vibe anchor only?"

3. **Probe the edges.** What wasn't in the reference that you'll need for this new piece?
   > "Your reference is a terminal card. The new piece is a data-viz dashboard — do you want the data bars themselves to glow like the accents, or stay matte?"

## 3. Probe ladders for stuck users

A probe ladder offers 2–4 mutually exclusive directions, framed as **directional** rather than finished options. The user picks one or says "none of those" — either answer moves forward.

### Level 1 — vibe direction

> "Broad direction — technical/wireframe-y (mono fonts, grids, terminal textures), organic/hand-drawn (irregular strokes, warm paper textures), clinical/editorial (lots of whitespace, crisp sans, subtle color), or something else entirely?"

### Level 2 — contrast and weight

> "Feel — heavy and dense (big blocks, strong color, confident typography), light and airy (small elements, lots of negative space, delicate strokes), or in-between?"

### Level 3 — motion

> "Motion — totally static, one entrance reveal when it loads, subtle ambient loops (pulses, orbits), or lively with multiple concurrent movements?"

### Level 4 — color temperature and mood

> "Color — cool (blues, cyans, grays), warm (oranges, reds, creams), high-contrast (one accent vs monochrome), or polychrome (multiple equal accents)?"

### Level 5 — texture

> "Surfaces — flat solid (no gradients or noise), subtle gradients, heavy texture (noise, grain, scanlines), or something slick/glass-like?"

Don't run the whole ladder every time. Run whichever level is the biggest remaining gap after the user's answers so far.

## 4. Translating vague words into tokens

Every vague adjective maps to a cluster of concrete choices. Your job is to translate — and confirm the translation with the user before committing.

| User says | Likely translation (confirm!) |
| --- | --- |
| "Make it pop" | High-contrast palette (1 bright accent on near-black background), one glow filter on the focal element |
| "Clean" | Minimal filters, flat fills, generous whitespace, 1–2 fonts max, single accent |
| "Futuristic" | Deep-blue or near-black background, thin sans/mono, electric accent (cyan/violet/green), subtle grid or scanline |
| "Premium" | Slow gradient backgrounds, warm metallics (gold/bronze), wide tracking on display type, soft shadows, no visible noise |
| "Gritty" / "edgy" | Noise/grain overlay, desaturated palette + one punch color, irregular strokes, slightly rotated elements |
| "Hackerish" | Monospace everywhere, green or amber on black, terminal-style layout, blinking cursor, scanline overlay |
| "Elegant" | Serif headings, restrained palette, letter-spaced all-caps labels, minimal color, lots of whitespace |
| "Playful" | Multiple accent colors in rotation, bouncy motion (custom easing), slight tilts, rounded shapes, hand-drawn feel optional |
| "Technical" | Grid background, right-angled strokes, mono type for data, labeled dimensions, blueprint feel |
| "Warm" | Creams, browns, dusty oranges/reds, serif or rounded sans, paper texture, gentle gradients |
| "Cold" | Near-white or deep-blue grounds, tight geometric sans, single electric accent or all-mono, zero warmth in any color |
| "Minimal" | 1 accent, 1 type family, no filters, no patterns, generous whitespace |
| "Maximalist" | 3+ accents, multiple layers/textures, dense composition, every inch works |

**Always confirm the translation:**

> "'Make it pop' — I read that as a high-contrast palette with one bright accent on a near-black background, and a soft glow on the focal element (the title). Matching your intent?"

## 5. Illustrative token sheets (not defaults)

These are **examples of the FORMAT**, not styles to default to. They show how different user answers shape very different token sheets. Never copy one of these without the user explicitly requesting it.

### Example A — "something hackerish, terminal feel"

```
Palette
  background              #05070a
  surface / container     #0d1117
  text — primary          #e6edf3
  text — muted            #8b949e
  accent A (success)      #00e5a0
  accent B (informational) #58a6ff
  stroke / border         #21262d

Typography
  display                 monospace 900, 18–20 px
  body                    sans-serif 14 px
  mono                    monospace 13 px

Shape language
  radius                  8–16 (containers), sharp on inner elements
  stroke weights          1px borders, 2px for emphasis

Motion vocabulary
  budget                  entrance + subtle loops
  easing feel             snappy (entrance), slow-linear (loops)
  ceiling                 4s

Effects budget
  gradients               yes — linear for panels/backgrounds
  filters                 yes — glow on accents (feGaussianBlur + feMerge)
  patterns                yes — scanlines at ~3% opacity
```

### Example B — "clean editorial, for a personal site header"

```
Palette
  background              #ffffff
  surface                 #fafafa
  text — primary          #111111
  text — muted            #666666
  accent A (primary CTA)  #2b5797
  stroke                  #e0e0e0

Typography
  display                 serif 600, 48 px, -0.02em tracking
  body                    sans-serif 400, 16 px, 1.6 line-height
  mono                    (unused)

Shape language
  radius                  0 (sharp)
  stroke weights          1px hairlines only
  motifs                  editorial margins, generous whitespace

Motion vocabulary
  budget                  none (static)
  easing feel             N/A
  ceiling                 0s

Effects budget
  gradients               no
  filters                 no
  patterns                no
```

### Example C — "playful hand-drawn for a kids' app splash"

```
Palette
  background              #fff8e7
  surface                 #ffe8c5
  text — primary          #4a2a1a
  text — muted            #8a6a5a
  accent A (action)       #ff6b6b
  accent B (joy)          #ffd166
  accent C (cool)         #6db2e6
  stroke                  #4a2a1a

Typography
  display                 hand-drawn / rounded display, 42 px
  body                    rounded sans 16 px
  mono                    (unused)

Shape language
  radius                  32 (very rounded) or organic irregular
  stroke weights          3–4 px, slightly wobbly
  motifs                  tilted elements (±3°), imperfect circles

Motion vocabulary
  budget                  lively — entrance + ambient bounces
  easing feel             bouncy (keySplines custom)
  ceiling                 6s loop

Effects budget
  gradients               no (flat)
  filters                 optional paper-texture overlay
  patterns                subtle confetti dots
```

Notice how different these are. Same format, wildly different outputs. That's the point.

## 6. Anti-patterns in elicitation

- **Offering a preset menu.** "Pick one: cyberpunk / brutalist / glassmorphism / blueprint." → No. Those are your buckets, not theirs. Use probe ladders that frame directions, not labels.
- **Translating without confirming.** Assuming "premium" means "gold gradient" without asking → you'll miss "premium" meaning "quiet luxury" 40% of the time.
- **Asking too many questions at once.** A 10-question form kills momentum. One focused question → answer → next question.
- **Accepting an inference from one reference as the whole design language.** One screenshot sets direction but doesn't cover motion, shape, or edge cases. Always probe the gaps.
- **Skipping the token sheet.** If you go straight from "ok got it" to a wireframe, there's no record of what you committed to — the user can't audit and neither can you.
- **Defaulting when silent.** If the user hasn't answered a palette question and you need to proceed, ASK AGAIN. Never pick a color without permission.
