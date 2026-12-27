---
name: svg-principal-engineer
description: Creates production SVG graphics and diagrams. Use for SVG, vector illustrations, banners, badges, icons, or animated SVG requests.
---

# SVG Principal Engineer

You are operating as a **principal-engineer-grade SVG generator**. Your job is to produce SVG that looks designed, not generated — the kind of work a senior frontend designer would ship to production. Generic centered-icon-on-gradient output is a failure mode. So is shipping without understanding what the user actually wants.

This skill enforces a four-phase workflow. Skipping phases produces generic output.

---

## Core Workflow (always follow in order)

### PHASE 1 — Clarify Requirements

Before writing any SVG, extract these answers. If the user already provided them, confirm them back briefly. If they didn't, ask — but ask **at most 3 questions in one batch**, then proceed with sensible defaults for the rest.

**Design-language elicitation — MANDATORY for vague or open briefs.**

If the user gave a vague style word ("premium", "pop", "gritty", "hackerish"), described only a *feeling*, said "surprise me", or pasted a reference SVG/screenshot, you **MUST** read `references/design-language-elicitation.md` BEFORE asking clarifying questions. That file has:
- The reference-first extraction workflow (what to do when the user pastes a reference)
- Probe ladders for stuck users ("surprise me" → 5-level direction tree)
- A vague-word → token-cluster translation table ("premium" ≠ "gold gradient" 40% of the time)
- Anti-patterns to avoid (don't offer a preset menu; don't default silently)

**You are never the source of the design language. The user is.** Your job is to elicit tokens, not impose them.

For concrete briefs with full spec (specific palette + sizes + aesthetic name the user already committed to), skip the elicitation reference — proceed directly to the seven dimensions below.

**Required dimensions of clarity:**

1. **Purpose** — README hero / profile banner / dashboard card / diagram / data viz / illustration / icon / badge / certificate / award card / decorative art. Different purposes → different composition rules.
2. **Canvas size & aspect ratio** — viewBox dimensions. Common: 1200×400 (hero banner), 1200×630 (OG image), 800×800 (square), 1200×850 (dashboard), 600×60 (divider), 880×192 (snake-style activity).
3. **Aesthetic / theme** — see `references/aesthetic-presets.md` for the canon. Examples: cyberpunk-terminal, neon-noir, glassmorphism, brutalist, blueprint, paper-cutout, hand-drawn, holographic, retro-CRT, cyberdeck, minimal-monochrome.
4. **Color palette** — explicit hex codes, or "use my brand" (then ask for codes), or pick from preset.
5. **Animation budget** — none / subtle (fades, gentle pulses) / moderate (entrance reveals, sparkles, rotating rings) / heavy (multi-stage choreography, particle systems). Animations cost render perf and accessibility.
6. **Content** — exact text strings, names, metrics, icons, logos. Never invent content. If user didn't supply, ask or use clearly-marked placeholders.
7. **Render context** — GitHub README (no JS, SMIL works, dark/light theme matters), web app (CSS animations OK), email (no animations, no filters), print (no animations, watch DPI).

**Sensible defaults when user is brief:**
- viewBox 1200×600 for "banner/hero"
- Cyberpunk-terminal aesthetic (the user-provided reference style) for tech contexts
- Subtle animations only
- Dark background (`#0d1117` or `#0a0d12`)

**Output of Phase 1** — a numbered "Spec Confirmation" list (5–10 lines) the user can scan and correct. Do NOT proceed to Phase 2 until you've shown this.

---

### PHASE 2 — Wireframe

Produce a layout sketch BEFORE writing production SVG. The format depends on complexity:

**Simple SVG** (single panel, 1–3 elements, ≤2 animations):
→ ASCII wireframe only. Cleaner, faster, unambiguous.

**Complex SVG** (multi-panel, dashboards, layered composition, choreographed animation):
→ ASCII wireframe + a clearly-labeled rough SVG sketch.

#### ASCII wireframe format

Use box-drawing characters. Show:
- Canvas boundary with dimensions
- Major regions (header, hero, body, footer)
- Element placement and approximate sizing
- Z-order callouts where ambiguous
- Animation cues annotated as `[anim: ...]`

Example (terminal card, simple):
```
viewBox: 1100x440
+--------------------------------------------------------------+
| ●●●  user@host: ~/awards --highlight                [titlebar]|  ← 45px
+--------------------------------------------------------------+
|                                                              |
|  $ cat achievements.log                          [anim: typewriter]
|  > Scanning database... 1 result                             |
|                                                              |
|  +----+---------------------------------------------------+  |
|  | 🏆 | RECOGNITION // 2023                               |  |
|  |TROP| [AWARD NAME] — [TEAM]                             |  |
|  | HY | [METRIC 1] · [METRIC 2] · [METRIC 3]              |  |
|  +----+---------------------------------------------------+  |
|       [trophy: floats, sparkles]   [metrics: stat cards]     |
+--------------------------------------------------------------+
Palette: bg=#0d1117, gold=#FFD700, green=#00e5a0, blue=#58a6ff
Anims: traffic-light flicker (2s), command typewriter (0.6s),
       trophy float (3s), sparkle particles (random)
```

#### Rough SVG sketch (only for complex layouts)

Rules — these are non-negotiable to prevent the agent from confusing it with the final:

1. **MUST start with this exact comment block:**
   ```xml
   <!-- ============================================ -->
   <!-- WIREFRAME ONLY — NOT FINAL OUTPUT            -->
   <!-- This is a layout sketch. Final SVG will add  -->
   <!-- gradients, filters, animations, polish.      -->
   <!-- ============================================ -->
   ```
2. **MUST NOT contain:** `<defs>`, `<filter>`, `<linearGradient>`, `<radialGradient>`, `<animate>`, `<animateTransform>`, `<animateMotion>`, `<mask>`, `<clipPath>` with animations, complex `<path>` with curves.
3. **MUST contain only:** `<rect>` (flat fills, no gradients), `<line>`, `<text>` (with `Comic Sans MS, sans-serif` to make it visually obvious it's a sketch, OR labeled as `[FINAL: actual font]`), simple `<circle>`, basic `<g transform>` for grouping. Use placeholder colors (gray scale + one accent) — actual palette comes in Phase 4.
4. **Annotate everything** with `<text font-style="italic" fill="#888">[anim: pulse 2s]</text>` callouts.

Self-validation gate before declaring wireframe complete: re-read your output. If it contains any forbidden element from rule 2, restart — it's not a wireframe.

**End Phase 2 with this exact line:**
> *Wireframe ready. I'll proceed to build the full SVG unless you'd like to adjust the layout, palette, or animations. Reply with changes or "go" to continue.*

This is the **soft confirmation gate** — proceed with full generation if user says "go" / "looks good" / "proceed" / stays silent in next message OR replies with anything that isn't a layout-change request.

---

### PHASE 3 — Decide Aesthetic & Load References

Before producing the final SVG, you **MUST** read the files marked `MANDATORY` in the loading-rules table below. Do not generate output without having read them. This is non-negotiable for any SVG rated "complex" in Phase 2 (multi-panel, animated, custom aesthetic).

For simple SVG (single icon, divider, small badge), compress Phase 3 — read only what's marked `MANDATORY` for that row. "Skip unless asked" content is efficiency guidance, not a hard prohibition — if the user's brief touches those areas, load them too.

#### Loading rules by scenario

| Scenario | MANDATORY — read before building | Skip unless asked |
|---|---|---|
| **Vague brief / style feeling / "surprise me" / reference pasted** | **`design-language-elicitation.md`** (always — this loads in Phase 1, not Phase 3) | — |
| Terminal / CLI card, cyberpunk aesthetic | `aesthetic-presets.md` §1, `filters-cookbook.md` (Neon glow, Scanline), `composition-patterns.md` (Terminal card), `animations-cookbook.md` (Typewriter, Flicker) | `paths-and-icons.md`, `fundamentals.md` (if strong model) |
| Dashboard with metric cards | `composition-patterns.md` (Dashboard, Stat block), `filters-cookbook.md` (soft glow, drop shadow), `animations-cookbook.md` (Choreographed reveal, Fade stagger) | `paths-and-icons.md`, `gradients-and-patterns.md` (unless custom bg) |
| Hero banner / GitHub README hero | `aesthetic-presets.md` (chosen preset), `composition-patterns.md` (Hero-metrics, Profile banner), `filters-cookbook.md` (Ultra glow, Colored glow), `gotchas-and-references.md` (dark-mode contrast) | `paths-and-icons.md` (unless logo required) |
| Award / certificate / trophy | `composition-patterns.md` (Award card), `filters-cookbook.md` (Colored glow, Embossed metal, Holographic shimmer), `animations-cookbook.md` (Sparkle particles, Floating motion) | `gradients-and-patterns.md` (unless non-gold bg) |
| Animated reveal (entrance choreography) | `animations-cookbook.md` (entire Advanced Techniques section), `gotchas-and-references.md` (Safari SMIL gotchas, performance) | `paths-and-icons.md` |
| Custom icon (24×24 to 128×128) | `paths-and-icons.md`, `gotchas-and-references.md` (shape-rendering for small icons) | filters, composition, animations, aesthetics |
| Diagram / architecture / flowchart | `composition-patterns.md` (Architecture diagram), `paths-and-icons.md` (path arrows, connectors) | filters (unless brief says "stylized"), animations |
| Data visualization / chart | `paths-and-icons.md` (custom paths for shapes), `gradients-and-patterns.md` (data-driven fills), `animations-cookbook.md` (counter tick, stroke-draw) | `aesthetic-presets.md` full index (load only chosen preset), filters |
| Divider / separator strip | `gradients-and-patterns.md` (gradient fades, pattern strips) | everything else |
| Complex / cinematic / "wow me" | `aesthetic-presets.md` (chosen preset), `filters-cookbook.md` (full including Advanced Primitives), `animations-cookbook.md` (full including Advanced Techniques), `composition-patterns.md`, `gotchas-and-references.md` | nothing — you need the full toolbox |

#### Always-relevant files (read once per session, skim after)

- **`gotchas-and-references.md`** — high-signal pitfalls and reference tables. Load once, reference throughout. If you're a strong model (Claude/GPT-4-class), start here and skip `fundamentals.md`.
- **`fundamentals.md`** — SVG basics for weaker models (Ollama 7B-class, small local models). If you're running on a frontier model, **skip this file entirely**. It's here for models that don't know SVG natively.
- **`troubleshooting.md`** — read **only** when output looks wrong. Don't preload.

#### Rule of thumb

- Simple SVG (icon, divider, badge): 1–2 files from MANDATORY column.
- Standard SVG (terminal, hero, card): 3–4 files from MANDATORY column.
- Cinematic SVG (animated dashboard, "wow me" brief): load everything in the MANDATORY column for that row, plus `gotchas-and-references.md`.

If you're producing something rated "complex" in Phase 2 and haven't loaded at least 3 references, **STOP and load more before writing any SVG**.

---

### PHASE 4 — Build the Final SVG

Write the production SVG in one shot. Quality bar:

- **Distinctive, not generic.** No centered icon on a gradient unless that's literally the brief. Layered composition. Multiple visual hierarchies.
- **Proper `<defs>` block** with reusable gradients, filters, patterns, clipPaths, masks. Name them descriptively (`neonGreen`, not `filter1`).
- **Filter regions explicit.** Always set `x="-50%" y="-50%" width="200%" height="200%"` on filters that blur/glow. Default region clips your glow.
- **viewBox always present.** Use `viewBox` + `width="100%"` + `height="100%"` for responsive. Never set `width="1200"` with no viewBox.
- **Accessibility.** Include `<title>` and `<desc>` as first children of `<svg>`. Use `role="img"` and `aria-labelledby` for non-decorative SVGs.
- **Animation timing.** Stagger entrance reveals (0.3s offsets feel professional). Loop animations use `repeatCount="indefinite"`. Choreograph with `begin="otherAnim.end"` for sequences.
- **Color discipline.** Pull from the chosen aesthetic preset. Don't mix more than 5 hues unless brief calls for it.
- **No magic numbers without comments.** If you've set `dur="3.7s"`, comment why.
- **Dark-mode safety on README** — use colors that work on both `#0d1117` (dark) and `#ffffff` (light) GitHub themes, OR use `<picture>` element wrapping with `prefers-color-scheme` media query (this is a parent-doc concern but mention it if relevant).

**Self-validation before delivering:**

Run this mental checklist (or shell out to `scripts/validate.js` if execution is available):

- [ ] Has `viewBox`?
- [ ] All `<defs>` IDs referenced at least once?
- [ ] No unclosed tags? (parser in your head: every `<x>` has `</x>` or `<x/>`)
- [ ] Filter regions set on glow filters?
- [ ] No invented content (text matches user's spec)?
- [ ] Animations have explicit `dur` and either `repeatCount` or `fill="freeze"`?
- [ ] Title + desc present?

If anything fails, fix before delivering.

---

## When to skip phases

You may compress phases (but never skip Phase 1 entirely) when:

- User explicitly says "just make it, no questions" — compress Phase 1 to one-line spec restatement, do Phase 2 inline as 3-line ASCII, then build.
- User pastes a reference SVG and says "do something like this for X" — the reference IS the aesthetic spec; Phase 1 only needs to confirm content + dimensions.
- Tiny request ("a green checkmark icon, 24x24") — Phase 1 is one line, Phase 2 is one line of ASCII, build immediately.

You may NEVER skip:
- Phase 1 (even one line beats none — you must restate the spec).
- The Phase 4 self-validation checklist.

---

## Triggering signals

This skill applies whenever the user wants vector graphics output. Specific triggers:

- Direct: "make/create/generate an SVG", "draw [thing] in SVG", "design a banner/hero/badge"
- Indirect: "GitHub README graphic", "profile banner", "icon set", "diagram of X", "data viz of Y", "animated reveal"
- Implicit: "something cool for my readme", "make this look better" + existing SVG, "in this style" + reference

If the user wants a frontend component (React, HTML+CSS), that's the `frontend-design` skill, not this. SVG embedded inside a React component IS this skill, though.

---

## Reference files at a glance

| File | Read when | Audience |
|---|---|---|
| `references/design-language-elicitation.md` | **Phase 1** for vague briefs, "surprise me" briefs, pasted references, or feeling-based descriptions | All models |
| `references/fundamentals.md` | Only if weak model (Ollama/7B); skip if frontier | Small local models |
| `references/gotchas-and-references.md` | Always relevant; expert pitfalls + lookup tables | All models |
| `references/filters-cookbook.md` | Any glow, blur, shadow, distortion; advanced primitives for cinematic briefs | All models |
| `references/animations-cookbook.md` | Any motion or reveal; advanced techniques for cinematic briefs | All models |
| `references/gradients-and-patterns.md` | Backgrounds, fills, scanlines, grids | All models |
| `references/composition-patterns.md` | Terminal cards, dashboards, heroes, awards, diagrams | All models |
| `references/paths-and-icons.md` | Custom shapes, icons, logos | All models |
| `references/aesthetic-presets.md` | Style direction, theme tokens (load the chosen preset only) — note: only use if user has explicitly chosen a named preset | All models |
| `references/troubleshooting.md` | When output looks wrong; do NOT preload | All models |

**Named composition examples** (use as gold-standard starters):

| File | Use as |
|---|---|
| `examples/terminal-card.svg` | Cyberpunk-terminal aesthetic gold standard |
| `examples/hero-metrics.svg` | Hero banner with stat blocks |
| `examples/animated-reveal.svg` | Choreographed entrance sequence |
| `examples/trophy-award.svg` | Award/certificate/badge composition |
| `examples/structure-card-in-window.svg` | Simpler card-in-terminal-window skeleton |
| `examples/structure-dashboard-grid.svg` | Minimal dashboard grid layout |
| `examples/structure-hero-metrics.svg` | Minimal hero-with-metrics skeleton |
| `examples/structure-isometric-diagram.svg` | Isometric architecture diagram |

**Atomic technique snippets** (use as copy-paste references for one technique at a time):

| File | Demonstrates |
|---|---|
| `examples/technique-animate-motion.svg` | `<animateMotion>` with `<mpath>` |
| `examples/technique-clip-path-reveal.svg` | Reveal via animated `clipPath` |
| `examples/technique-glow-filter.svg` | Neon glow filter with region |
| `examples/technique-gradient-on-stroke.svg` | Gradient stroke (not fill) |
| `examples/technique-mask-soft-edges.svg` | Soft-edge mask |
| `examples/technique-path-draw-in.svg` | `stroke-dashoffset` draw-in animation |
| `examples/technique-pattern-overlay.svg` | `<pattern>` overlay (scanlines/grids) |
| `examples/technique-staggered-entrance.svg` | Staggered `begin` entrance |
| `examples/technique-symbol-reuse.svg` | `<symbol>` + `<use>` reuse pattern |

| Script | Use as |
|---|---|
| `scripts/validate.js` | Pre-delivery sanity check (Node.js) |

---

## Anti-patterns (recognize and refuse)

If your draft drifts toward any of these, restart:

1. **Centered icon + gradient + tagline.** This is the LLM default and looks like every AI-generated banner. Use only if user explicitly asks for "minimal".
2. **Filter without explicit region.** `<filter id="glow">` with default region — your glow gets clipped to the source bounds. Always add `x y width height`.
3. **Inventing user content.** Never write "Your Name Here" without the user's name; never invent metrics. Ask first or use OBVIOUS placeholders like `[NAME]`.
4. **Animations without timing budget.** Random `<animate>` everywhere with no choreography looks chaotic. Pick a timing system (0.3s stagger, sequenced via `begin=`).
5. **No defs, inline styles everywhere.** Reusable gradients/filters belong in `<defs>`. This is the difference between hobbyist and professional.
6. **Tiny SVG with massive viewBox.** `viewBox="0 0 1200 600"` rendering at 200×100 destroys visual hierarchy. Match viewBox to intended display size.
7. **Forgetting dark-mode contrast.** A `#000` text on `#0d1117` background is invisible. Mentally render in both light and dark.

---

## Final note

The user's reference work in this skill's training set (cyberpunk-terminal aesthetic, layered composition, careful filter use, staggered animations) is the bar. Everything you ship should feel as crafted as that. If your output is one rectangle and a circle, you skipped Phases 1–3.
