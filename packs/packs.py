#!/usr/bin/env python3
"""Keep the skill packs in this folder up to date with their originals.

  packs.py status [pack ...]           show what each copy is missing
  packs.py update [pack ...] [--push]  merge the original into prax-main
  packs.py pin KIT_DIR                 write the packs' lines in a claude-cloud-kit checkout

See README.md in this folder.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRANCH = "prax-main"
MARKER = "# Packs: written by packs/packs.py in praxstack/skills-and-personas. Change them there."


class PackError(Exception):
    pass


def git(folder, *args, check=True):
    done = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True)
    if check and done.returncode:
        raise PackError(f"git {args[0]} failed: {done.stderr.strip()}")
    return done


def out(folder, *args):
    return git(folder, *args).stdout.strip()


def load(root):
    """Return the configured packs that have a submodule, by name."""
    config = json.loads((root / "packs.json").read_text())
    return {name: pack for name, pack in config.items() if git(root, "ls-files", "-s", name).stdout.startswith("160000")}


def fetch_ours(folder):
    """Bring in the full history of prax-main. Submodules start shallow, which breaks ancestry checks."""
    deep = ["--unshallow"] if out(folder, "rev-parse", "--is-shallow-repository") == "true" else []
    git(folder, "fetch", "-q", *deep, "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")


def checkout(root, name):
    """Return the pack's folder, checked out at its recorded commit if it was still empty."""
    folder = root / name
    if not (folder / ".git").exists():
        git(root, "submodule", "update", "--init", name)
    return folder


def fetch(root, name, pack):
    """Bring in the full history of prax-main and of the original's default branch."""
    folder = checkout(root, name)
    fetch_ours(folder)
    git(folder, "fetch", "-q", "--no-tags", pack["upstream"], "+HEAD:refs/remotes/upstream/HEAD")
    return folder


def counts(folder):
    ours, theirs = out(folder, "rev-list", "--left-right", "--count", f"origin/{BRANCH}...upstream/HEAD").split()
    return int(ours), int(theirs)


def status(root, packs):
    for name, pack in packs.items():
        ours, theirs = counts(fetch(root, name, pack))
        print(f"{name}: {theirs} new commits in the original, {ours} commits of our own")
    return 0


def update(root, packs, push):
    """Merge each original. Conflicts are left in the folder for someone to resolve."""
    failed = 0
    for name, pack in packs.items():
        folder = fetch(root, name, pack)
        if out(folder, "status", "--porcelain"):
            print(f"{name}: skipped, it has uncommitted changes")
            failed = 1
            continue
        elsewhere = out(folder, "rev-parse", "--abbrev-ref", "HEAD") != BRANCH
        if elsewhere and out(folder, "rev-list", "--count", f"origin/{BRANCH}..HEAD") != "0":
            print(f"{name}: skipped, it has commits that are not on {BRANCH}. Merge them into {BRANCH} first:")
            print(f"  {out(folder, 'log', '-1', '--format=%h %s')}")
            failed = 1
            continue
        unpushed = git(folder, "rev-list", "--count", f"origin/{BRANCH}..{BRANCH}", check=False).stdout.strip()
        if unpushed not in ("", "0"):
            git(folder, "checkout", "-q", BRANCH)
            if git(folder, "merge-base", "--is-ancestor", f"origin/{BRANCH}", BRANCH, check=False).returncode:
                print(f"{name}: skipped, the local {BRANCH} and the one on GitHub have diverged")
                failed = 1
                continue
        else:
            git(folder, "checkout", "-q", "-B", BRANCH, f"origin/{BRANCH}")
        before = out(folder, "rev-parse", "HEAD")
        if git(folder, "merge", "--no-edit", "--commit", "--no-squash", "upstream/HEAD", check=False).returncode:
            files = out(folder, "diff", "--name-only", "--diff-filter=U").splitlines()
            if not files:
                raise PackError(f"{name}: the merge failed without conflicts, look in {folder}")
            print(f"{name}: {len(files)} files conflict. Resolve them in {folder}, commit, and run update again:")
            print("\n".join(f"  {file}" for file in files))
            failed = 1
            continue
        after = out(folder, "rev-parse", "HEAD")
        if push:
            git(folder, "push", "-q", "origin", BRANCH)
        git(root, "add", name)
        print(f"{name}: {'already up to date' if before == after else f'{before[:9]} is now {after[:9]}'}")
    return failed


def repo_name(url):
    """Return owner/repo for an HTTPS or SSH GitHub address."""
    return re.split(r"github\.com[:/]", url)[-1].removesuffix(".git")


def skills(folder, pack):
    """Yield (path, shelf name) for every committed skill the pack puts on the shelf."""
    committed = set(out(folder, "ls-tree", "-rz", "--name-only", "HEAD").split("\0"))
    for pattern in pack.get("shelf", []):
        for path in sorted(folder.glob(pattern)):
            if (path / "SKILL.md").relative_to(folder).as_posix() in committed:
                yield path.relative_to(folder).as_posix(), pack.get("rename", {}).get(path.name, path.name)


def pin(root, packs, kit):
    """Rewrite the packs' part of the kit. Every line names a full commit that is on GitHub."""
    shelf = kit / "skills" / "shelf.txt"
    text = shelf.read_text()
    if MARKER not in text:
        raise PackError(f"{shelf} has no line that says: {MARKER}")
    kept = text.split(MARKER)[0]
    taken = {(line.split() + [""])[3] or line.split()[2].rsplit("/", 1)[-1]
             for line in kept.splitlines() if line and not line.startswith("#")}
    lines, pins = [MARKER], {}
    for name, pack in packs.items():
        folder = checkout(root, name)
        commit = out(folder, "rev-parse", "HEAD")
        if out(folder, "status", "--porcelain"):
            raise PackError(f"{name}: it has uncommitted changes, so commit and push them first")
        fetch_ours(folder)
        if git(folder, "merge-base", "--is-ancestor", commit, f"origin/{BRANCH}", check=False).returncode:
            raise PackError(f"{name}: {commit[:9]} is not on GitHub's {BRANCH} yet, so push it first")
        repo = repo_name(out(folder, "remote", "get-url", "origin"))
        if "pin" in pack:
            file = kit / pack["pin"]
            if not file.is_file():
                raise PackError(f"{name}: {file} does not exist")
            comments = [old for old in file.read_text().splitlines() if old.startswith("#")]
            pins[file] = "\n".join([*comments, f"{repo} {commit}"]) + "\n"
            continue
        lines.append(f"# {name}")
        for path, shelf_name in skills(folder, pack):
            if shelf_name in taken:
                raise PackError(f"{name}: {shelf_name} is already on the shelf, so give it another name in packs.json")
            taken.add(shelf_name)
            lines.append(f"{repo} {commit} {path}" + ("" if path.endswith(f"/{shelf_name}") else f" {shelf_name}"))
    shelf.write_text(kept + "\n".join(lines) + "\n")
    for file, text in pins.items():
        file.write_text(text)
    print(f"Pinned {', '.join(packs)}")
    return 0


def main(argv=None, root=HERE):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("status", "update"):
        commands.add_parser(command).add_argument("packs", nargs="*")
    commands.choices["update"].add_argument("--push", action="store_true", help=f"push the merged {BRANCH}")
    commands.add_parser("pin").add_argument("kit", type=Path)
    args = parser.parse_args(argv)
    try:
        packs = load(root)
        if args.command == "pin":
            return pin(root, packs, args.kit)
        unknown = [name for name in args.packs if name not in packs]
        if unknown:
            raise PackError(f"no such pack: {', '.join(unknown)}")
        chosen = {name: packs[name] for name in args.packs or packs}
        return status(root, chosen) if args.command == "status" else update(root, chosen, args.push)
    except PackError as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
