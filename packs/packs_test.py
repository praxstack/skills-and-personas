#!/usr/bin/env python3
"""Tests for packs.py, on throwaway git repositories."""
import json
import os
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

import packs

FULL_NAME = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
             "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
             "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "protocol.file.allow", "GIT_CONFIG_VALUE_0": "always"}


def sh(folder, *args):
    return subprocess.run(["git", "-C", str(folder), *args], check=True, capture_output=True, text=True).stdout.strip()


def commit(folder, files, message="change"):
    for name, text in files.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    sh(folder, "add", "-A")
    sh(folder, "commit", "-qm", message)
    return sh(folder, "rev-parse", "HEAD")


class PacksTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        old = dict(os.environ)
        self.addCleanup(lambda: (os.environ.clear(), os.environ.update(old)))
        os.environ.update(FULL_NAME)
        base = Path(temp.name).resolve()
        self.original, self.fork, self.kit = base / "original", base / "fork.git", base / "kit"
        self.root = base / "home" / "packs"
        self.root.mkdir(parents=True)
        subprocess.run(["git", "init", "-q", "-b", "main", self.original], check=True)
        commit(self.original, {"skills/one/SKILL.md": "one\n", "skills/two/SKILL.md": "two\n", "skills/notes.md": "x\n"})
        subprocess.run(["git", "clone", "-q", "--bare", self.original, self.fork], check=True)
        sh(self.fork, "branch", "prax-main")
        subprocess.run(["git", "init", "-q", "-b", "main", self.root.parent], check=True)
        sh(self.root.parent, "submodule", "--quiet", "add", "-b", "prax-main", str(self.fork), "packs/demo")
        self.configure()
        (self.kit / "skills").mkdir(parents=True)
        (self.kit / "tools").mkdir()
        self.shelf = self.kit / "skills" / "shelf.txt"
        self.shelf.write_text(f"# Shelf\nsome/repo {'a' * 40} skills/kept\n{packs.MARKER}\nold line\n")

    def configure(self, **pack):
        config = {"demo": {"upstream": str(self.original), "shelf": ["skills/*"], **pack}, "absent": {"upstream": "x"}}
        (self.root / "packs.json").write_text(json.dumps(config))

    def run_packs(self, *args):
        self.output = StringIO()
        with redirect_stdout(self.output), redirect_stderr(self.output):
            return packs.main([str(arg) for arg in args], self.root)

    def test_update_merges_the_original_and_keeps_our_edit(self):
        demo = self.root / "demo"
        sh(demo, "checkout", "-q", "-B", "prax-main")
        commit(demo, {"skills/one/SKILL.md": "ours\n"})
        sh(demo, "push", "-q", "origin", "prax-main")
        commit(self.original, {"skills/three/SKILL.md": "three\n"})
        self.assertEqual(self.run_packs("update", "--push"), 0, self.output.getvalue())
        self.assertEqual((demo / "skills/one/SKILL.md").read_text(), "ours\n")
        self.assertTrue((demo / "skills/three/SKILL.md").exists())
        self.assertEqual(sh(self.fork, "rev-parse", "prax-main"), sh(demo, "rev-parse", "HEAD"))
        self.assertIn(sh(demo, "rev-parse", "HEAD"), sh(self.root, "ls-files", "-s", "demo"))

    def test_update_finishes_the_merge_whatever_the_git_settings_say(self):
        demo = self.root / "demo"
        for number, option in enumerate(("--no-commit", "--squash")):
            sh(demo, "config", "branch.prax-main.mergeoptions", option)
            sh(demo, "checkout", "-q", "-B", "prax-main")
            commit(demo, {f"ours{number}": "x\n"})
            theirs = commit(self.original, {f"theirs{number}": "x\n"})
            self.assertEqual(self.run_packs("update", "--push"), 0, self.output.getvalue())
            sh(self.fork, "merge-base", "--is-ancestor", theirs, "prax-main")

    def test_update_reports_conflicts_then_accepts_the_resolution(self):
        demo = self.root / "demo"
        sh(demo, "checkout", "-q", "-B", "prax-main")
        ours = commit(demo, {"skills/one/SKILL.md": "ours\n"})
        sh(demo, "push", "-q", "origin", "prax-main")
        commit(self.original, {"skills/one/SKILL.md": "theirs\n"})
        self.assertEqual(self.run_packs("update", "--push"), 1)
        self.assertIn("skills/one/SKILL.md", self.output.getvalue())
        self.assertEqual(sh(self.fork, "rev-parse", "prax-main"), ours)
        self.assertEqual(self.run_packs("update", "--push"), 1, "an unfinished merge must be left alone")
        commit(demo, {"skills/one/SKILL.md": "both\n"})
        self.assertEqual(self.run_packs("update", "--push"), 0, self.output.getvalue())
        self.assertEqual(sh(self.fork, "show", "prax-main:skills/one/SKILL.md"), "both")

    def test_update_never_drops_local_commits(self):
        demo = self.root / "demo"
        sh(demo, "checkout", "-q", "-B", "prax-main")
        local = commit(demo, {"skills/one/SKILL.md": "not pushed\n"})
        self.assertEqual(self.run_packs("update"), 0, self.output.getvalue())
        self.assertEqual(sh(demo, "rev-parse", "HEAD"), local)

    def test_update_stops_at_commits_made_off_the_branch(self):
        demo = self.root / "demo"
        sh(demo, "checkout", "-q", "--detach")
        local = commit(demo, {"skills/one/SKILL.md": "not on a branch\n"})
        self.assertEqual(self.run_packs("update"), 1)
        self.assertIn("not on prax-main", self.output.getvalue())
        self.assertEqual(sh(demo, "rev-parse", "HEAD"), local)

    def test_pin_works_from_a_shallow_clone_behind_the_fork(self):
        demo = self.root / "demo"
        recorded = sh(demo, "rev-parse", "HEAD")
        sh(demo, "checkout", "-q", "-B", "prax-main")
        for text in ("a\n", "b\n"):
            commit(demo, {"skills/one/SKILL.md": text})
        sh(demo, "push", "-q", "origin", "prax-main")
        url = self.fork.as_uri()
        sh(self.root, "rm", "-qf", "demo")
        subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", "prax-main", url, demo], check=True)
        sh(demo, "fetch", "-q", "--depth", "1", "origin", recorded)
        sh(demo, "checkout", "-q", recorded)
        sh(self.root, "add", "demo")
        self.assertEqual(self.run_packs("pin", self.kit), 0, self.output.getvalue())
        self.assertIn(recorded, self.shelf.read_text())

    def test_pin_fetches_a_pack_that_is_not_checked_out(self):
        recorded = sh(self.root / "demo", "rev-parse", "HEAD")
        sh(self.root, "submodule", "--quiet", "deinit", "-f", "demo")
        self.assertEqual(self.run_packs("pin", self.kit), 0, self.output.getvalue())
        self.assertIn(recorded, self.shelf.read_text())

    def test_pin_refuses_uncommitted_skills(self):
        new = self.root / "demo/skills/new/SKILL.md"
        new.parent.mkdir()
        new.write_text("new\n")
        before = self.shelf.read_text()
        self.assertEqual(self.run_packs("pin", self.kit), 1)
        self.assertIn("uncommitted", self.output.getvalue())
        self.assertEqual(self.shelf.read_text(), before)

    def test_pin_leaves_out_skills_git_ignores(self):
        demo = self.root / "demo"
        local = demo / "skills/local/SKILL.md"
        local.parent.mkdir()
        local.write_text("local\n")
        Path(sh(demo, "rev-parse", "--absolute-git-dir"), "info/exclude").write_text("skills/local/\n")
        self.assertEqual(self.run_packs("pin", self.kit), 0, self.output.getvalue())
        self.assertNotIn("skills/local", self.shelf.read_text())

    def test_pin_writes_full_commits_and_keeps_other_lines(self):
        self.configure(rename={"two": "demo-two"})
        self.assertEqual(self.run_packs("pin", self.kit), 0, self.output.getvalue())
        head = sh(self.root / "demo", "rev-parse", "HEAD")
        self.assertEqual(self.shelf.read_text().splitlines()[1:], [
            f"some/repo {'a' * 40} skills/kept", packs.MARKER, "# demo",
            f"{str(self.fork).removesuffix('.git')} {head} skills/one",
            f"{str(self.fork).removesuffix('.git')} {head} skills/two demo-two"])
        before = self.shelf.read_text()
        self.assertEqual(self.run_packs("pin", self.kit), 0)
        self.assertEqual(self.shelf.read_text(), before)

    def test_pin_refuses_a_taken_name_and_an_unpushed_commit(self):
        self.configure(rename={"one": "kept"})
        before = self.shelf.read_text()
        self.assertEqual(self.run_packs("pin", self.kit), 1)
        self.assertIn("already on the shelf", self.output.getvalue())
        self.configure()
        commit(self.root / "demo", {"skills/one/SKILL.md": "not pushed\n"})
        self.assertEqual(self.run_packs("pin", self.kit), 1)
        self.assertIn("not on GitHub", self.output.getvalue())
        self.assertEqual(self.shelf.read_text(), before)

    def test_repo_name_is_the_same_for_https_and_ssh(self):
        for url in ("https://github.com/o/r", "https://github.com/o/r.git", "git@github.com:o/r.git", "ssh://git@github.com/o/r"):
            self.assertEqual(packs.repo_name(url), "o/r")

    def test_pin_file_gets_one_line(self):
        self.configure(shelf=[], pin="tools/demo.txt")
        before = self.shelf.read_text()
        self.assertEqual(self.run_packs("pin", self.kit), 1, "a missing file must stop it before it writes")
        self.assertEqual(self.shelf.read_text(), before)
        (self.kit / "tools/demo.txt").write_text("# About\nold/repo 123\n")
        self.assertEqual(self.run_packs("pin", self.kit), 0, self.output.getvalue())
        lines = (self.kit / "tools/demo.txt").read_text().splitlines()
        self.assertEqual((len(lines), lines[0]), (2, "# About"))
        self.assertTrue(lines[1].endswith(sh(self.root / "demo", "rev-parse", "HEAD")))


if __name__ == "__main__":
    unittest.main()
