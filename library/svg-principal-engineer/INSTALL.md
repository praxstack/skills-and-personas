# svg-principal-engineer — Install Guide

**This file is for humans installing the skill.** Agents should read `SKILL.md`, not this file.

## What it is

A self-contained skill folder that turns any LLM agent into a principal-engineer-grade SVG generator. Works across Claude, GPT-4, Gemini, and smaller local models (Ollama 7B-class).

## Install per host

### Claude (claude.ai / Claude Code)
- **Claude Code:** copy this folder to `~/.claude/skills/svg-principal-engineer/`
- **claude.ai:** zip the folder and upload as a `.skill` file via the Skills panel

### Cursor, Cline, Continue, Aider, Roo
Add the folder path to the assistant's custom rules or project-context config, and reference `SKILL.md` from the system prompt.

### OpenAI GPTs, custom assistants
Paste `SKILL.md` content into the GPT's instructions. Reference files load on demand by path.

### Ollama, LM Studio, local models via OpenWebUI / Open Interpreter
Include `SKILL.md` in the system prompt. Pass the relevant `references/*.md` file into context when the user's request matches that domain — see the loading-rules table in `SKILL.md` §Phase 3.

For small models (7B–13B), also load `references/fundamentals.md` — frontier models can skip it.

### Generic workflows
Any agent that can read a folder: point it at this directory and tell it to start with `SKILL.md`.

## Validation

```bash
node scripts/validate.js path/to/output.svg
# or pipe stdin
cat output.svg | node scripts/validate.js
```

Catches:
- Missing viewBox
- Filters without explicit region (silent killer of glows)
- References to undefined IDs
- Animations without `dur`
- Wireframe leakage in production output
- Missing accessibility on non-decorative SVGs

Exit 0 on pass, exit 1 with errors. Pipeable into CI.

## Folder layout

```
svg-principal-engineer/
├── SKILL.md                          # workflow + triggers (agents read this)
├── INSTALL.md                        # this file
├── references/
│   ├── design-language-elicitation.md # Phase 1 elicitation: probes, vague-word translation
│   ├── fundamentals.md                # SVG basics (for weak models only)
│   ├── gotchas-and-references.md      # expert pitfalls + lookup tables
│   ├── filters-cookbook.md            # recipes + advanced primitives
│   ├── animations-cookbook.md         # recipes + advanced techniques
│   ├── gradients-and-patterns.md      # bg, scanlines, grids, dots
│   ├── composition-patterns.md        # terminal cards, dashboards, heroes
│   ├── paths-and-icons.md             # path commands + icon library
│   ├── aesthetic-presets.md           # 12 named themes with full token sets
│   └── troubleshooting.md             # filter clipping, animation jank, etc.
├── examples/
│   ├── terminal-card.svg                    # cyberpunk terminal gold standard
│   ├── hero-metrics.svg                     # GitHub profile banner
│   ├── animated-reveal.svg                  # choreographed entrance
│   ├── trophy-award.svg                     # award/certificate composition
│   ├── structure-card-in-window.svg         # simpler card-in-window skeleton
│   ├── structure-dashboard-grid.svg         # minimal dashboard grid
│   ├── structure-hero-metrics.svg           # minimal hero-with-metrics skeleton
│   ├── structure-isometric-diagram.svg      # isometric architecture diagram
│   ├── technique-animate-motion.svg         # <animateMotion> + <mpath>
│   ├── technique-clip-path-reveal.svg       # animated clipPath reveal
│   ├── technique-glow-filter.svg            # neon glow with region
│   ├── technique-gradient-on-stroke.svg     # gradient stroke
│   ├── technique-mask-soft-edges.svg        # soft-edge mask
│   ├── technique-path-draw-in.svg           # stroke-dashoffset draw-in
│   ├── technique-pattern-overlay.svg        # pattern overlay
│   ├── technique-staggered-entrance.svg     # staggered begin entrance
│   └── technique-symbol-reuse.svg           # <symbol> + <use> pattern
└── scripts/
    └── validate.js                   # pre-delivery sanity check (Node.js)
```

## License

Use freely. Attribution appreciated but not required.
