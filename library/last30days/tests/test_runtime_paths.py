from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_ROOT = SKILL_ROOT / "scripts"


def _load_prescriptions():
    sys.path.insert(0, str(SCRIPTS_ROOT))
    from lib import prescriptions  # noqa: PLC0415

    return prescriptions


class RuntimePathTests(unittest.TestCase):
    def test_prescription_commands_target_the_loaded_skill_install(self):
        prescriptions = _load_prescriptions()
        expected_engine = SCRIPTS_ROOT / "last30days.py"

        self.assertIn(str(expected_engine), prescriptions.SETUP_BROWSER_COOKIES_CLI)
        self.assertIn(str(expected_engine), prescriptions.SETUP_GITHUB_CLI)
        self.assertIn(str(expected_engine), prescriptions.get("unknown", "failure").fix_cli)

    def test_verification_bundle_uses_the_skill_repository_root(self):
        spec = importlib.util.spec_from_file_location(
            "verify_v3", SCRIPTS_ROOT / "verify_v3.py"
        )
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(module)

        self.assertEqual(module.SKILL_ROOT, SKILL_ROOT)
        self.assertTrue(SKILL_ROOT.is_relative_to(module.REPO_ROOT))

    def test_skill_commands_do_not_depend_on_the_current_working_directory(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPTS_ROOT / "last30days.py"), "--preflight"],
            cwd="/tmp",
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("last30days preflight", result.stdout)

    def test_skill_docs_use_the_loaded_skill_directory_for_engine_calls(self):
        skill_text = (SKILL_ROOT / "SKILL.md").read_text()

        stale_path = '"${LAST30DAYS_PYTHON:-python3}" skills/last30days/scripts/last30days.py'
        self.assertNotIn(stale_path, skill_text)
        self.assertIn("${SKILL_DIR}/scripts/last30days.py", skill_text)

    def test_packaging_scripts_resolve_symlinked_skill_paths(self):
        for name in ("build-skill.sh", "test-v1-vs-v2.sh"):
            script = (SCRIPTS_ROOT / name).read_text()
            self.assertIn("pwd -P", script)


if __name__ == "__main__":
    unittest.main()
