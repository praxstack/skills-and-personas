# Skill library

Agent skills that other setups install by name, one folder per skill. Most were
written by other people and are kept here so that a cloud setup script, which
cannot read private repositories, can fetch them all from one public place.

- [SOURCES.md](SOURCES.md) lists where each skill came from and its licence.
- `licenses/` holds the licence text of each source. A skill folder that has its
  own licence file follows that file.
- `sources.json` is the same list for scripts.

There are more than 1,200 skills here. Do not install them all at once: an
assistant picks worse from a long list. Copy the few you need.

Licences differ. Skills from trailofbits/skills are CC-BY-SA-4.0 and those from
OpenZeppelin are AGPL-3.0, so what you build from their text carries the same terms.

These are copies, sometimes older or lightly edited: links between skills point to
the neighbouring folder here, and the Word, PDF and Excel converters no longer empty
the output folder first. Skills that link to each other (such as `doca-*`) need their
neighbours installed too. A few, such as `rag-perf`, work inside their source project. For the newest version, use
the original repository, and report bugs there. Prax's own portfolio is in `skills/` and `new-skills/`.

What goes in: only skills whose licence allows sharing, with no personal details,
keys or private paths.

Install one:

```bash
cp -r library/<skill-name> ~/.claude/skills/
```
