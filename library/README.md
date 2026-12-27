# Skill library

Agent skills that other setups install by name, one folder per skill. Most were
written by other people and are kept here so that a cloud setup script, which
cannot read private repositories, can fetch them all from one public place.

- [SOURCES.md](SOURCES.md) lists where each skill came from and its licence.
- `licenses/` holds the licence text of each source. A skill folder that has its
  own licence file follows that file.
- `sources.json` is the same list for scripts.

These are copies, sometimes older or lightly edited. For the newest version, use
the original repository, and report bugs there. Prax's own portfolio is in `skills/` and `new-skills/`.

What goes in: only skills whose licence allows sharing, with no personal details,
keys or private paths.

Install one:

```bash
cp -r library/<skill-name> ~/.claude/skills/
```
