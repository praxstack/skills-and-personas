# Skill packs

Our own copies of skill packs made by other people. Each folder is a submodule that points at our fork, on its `prax-main` branch. That branch holds the original plus our edits.

| Pack | Original | Our edits |
|---|---|---|
| `pstack` | [cursor/plugins](https://github.com/cursor/plugins) | Names no model and no host. The rules are in its `pstack/PORTABILITY.md`. |
| `tstack` | [t3dotgg/tstack](https://github.com/t3dotgg/tstack) | The review skills use whatever models the machine has. `pr-wait` does more, see its `SOURCE.md`. `full-send` also deploys when the repository says how. |
| `gstack` | [garrytan/gstack](https://github.com/garrytan/gstack) | None |
| `mattpocock` | [mattpocock/skills](https://github.com/mattpocock/skills) | None |
| `superpowers` | [obra/superpowers](https://github.com/obra/superpowers) | None |

A plain `git clone` of this repository leaves these folders empty. To fill one, run `git submodule update --init packs/<name>`.

## Take in new versions

```bash
python3 packs/packs.py status          # what the originals have that we don't
python3 packs/packs.py update          # merge them into our local prax-main
python3 packs/packs.py update --push   # the same, then push prax-main
```

If our edits and the original changed the same lines, `update` lists the files and stops there. Resolve them in that folder, commit, and run it again.

For `pstack`, always run `update` without `--push` first, then the three checks listed in its `CLAUDE.md`. A merge without conflicts can still bring back a model name. Push when they pass.

Then read what changed, commit the new submodule commits here, and open a pull request.

## Send them to cloud environments

[claude-cloud-kit](https://github.com/praxstack/claude-cloud-kit) installs the packs. It names exact commits, so nothing reaches an environment until this is run and merged there:

```bash
python3 packs/packs.py pin ../claude-cloud-kit
```

`packs.json` says which skills go in, and gives a new name to any that clash.

## Add a pack

1. Fork the original and push a `prax-main` branch.
2. Run `git submodule add -b prax-main <fork> packs/<name>`.
3. Add it to `packs.json` and to the table above.

Tests: `python3 packs/packs_test.py`
