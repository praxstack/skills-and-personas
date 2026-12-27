from __future__ import annotations

import importlib
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_ROOT = SKILL_ROOT / "scripts"


def _load_modules():
    import sys

    if str(SCRIPTS_ROOT) not in sys.path:
        sys.path.insert(0, str(SCRIPTS_ROOT))
    env = importlib.import_module("lib.env")
    cookie_extract = importlib.import_module("lib.cookie_extract")
    setup_wizard = importlib.import_module("lib.setup_wizard")
    return env, cookie_extract, setup_wizard


class ZenBrowserSupportTests(unittest.TestCase):
    def test_from_browser_zen_is_a_supported_silent_browser(self):
        env, _, _ = _load_modules()

        self.assertEqual(env.cookie_extraction_browsers({"FROM_BROWSER": "zen"}), ["zen"])
        self.assertIn("zen", env.cookie_extraction_browsers({"FROM_BROWSER": "auto"}))

    def test_bird_cookie_search_is_primary_before_paid_x_backends(self):
        env, _, _ = _load_modules()

        self.assertEqual(env.X_BACKEND_ORDER, ("bird", "xai", "xurl", "xquik"))
        self.assertEqual(
            env.get_x_source_with_method(
                {"XAI_API_KEY": "configured", "AUTH_TOKEN": "cookie", "CT0": "cookie"}
            ),
            ("bird", "env"),
        )

    def test_zen_profiles_directory_is_discovered_on_macos(self):
        _, cookie_extract, _ = _load_modules()
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            zen_root = home / "Library" / "Application Support" / "zen"
            zen_root.mkdir(parents=True)
            with patch.object(cookie_extract.platform, "system", return_value="Darwin"), patch.object(
                cookie_extract.Path, "home", return_value=home
            ):
                self.assertEqual(cookie_extract._get_zen_profiles_dir(), zen_root)

    def test_partial_profile_cookie_results_continue_to_next_profile(self):
        _, cookie_extract, _ = _load_modules()
        with tempfile.TemporaryDirectory() as tmp:
            profiles = Path(tmp)
            first = profiles / "Profile 1"
            second = profiles / "Profile 2"
            first.mkdir()
            second.mkdir()
            (first / "cookies.sqlite").touch()
            (second / "cookies.sqlite").touch()
            with patch.object(
                cookie_extract,
                "_find_default_profile",
                return_value=first,
            ), patch.object(
                cookie_extract,
                "_query_cookies_db",
                side_effect=[
                    {"ct0": "partial"},
                    {"auth_token": "auth", "ct0": "complete"},
                ],
            ):
                self.assertEqual(
                    cookie_extract._try_firefox_dir(
                        profiles, ".x.com", ["auth_token", "ct0"]
                    ),
                    {"auth_token": "auth", "ct0": "complete"},
                )

    def test_partial_cookie_results_continue_to_next_browser(self):
        env, cookie_extract, _ = _load_modules()
        config = {"FROM_BROWSER": "zen,firefox"}
        domains = {
            "x": {
                "domain": ".x.com",
                "cookies": ["auth_token", "ct0"],
                "mapping": {"auth_token": "AUTH_TOKEN", "ct0": "CT0"},
            }
        }
        with patch.object(env, "COOKIE_DOMAINS", domains), patch.object(
            cookie_extract,
            "extract_cookies",
            side_effect=[
                {"ct0": "partial"},
                {"auth_token": "auth", "ct0": "complete"},
            ],
        ):
            self.assertEqual(
                env.extract_browser_credentials(config),
                {"AUTH_TOKEN": "auth", "CT0": "complete"},
            )

    def test_setup_status_does_not_claim_unpersisted_browser(self):
        _, _, setup_wizard = _load_modules()
        status = setup_wizard.get_setup_status_text(
            {
                "cookies_found": {"x": "chrome"},
                "env_written": True,
                "browser_persisted": False,
            }
        )
        self.assertIn("browser selection was not persisted", status)

    def test_x_backend_exception_can_fail_over(self):
        _, _, _ = _load_modules()
        pipeline = importlib.import_module("lib.pipeline")
        subquery = SimpleNamespace(search_query="openai agents")
        runtime = SimpleNamespace(x_search_backend=None)
        with patch.object(
            pipeline.env, "x_backend_chain", return_value=["xai", "xurl"]
        ), patch.object(
            pipeline,
            "_fetch_x_backend",
            side_effect=[RuntimeError("HTTP 401"), ([{"id": "fallback"}], "")],
        ):
            items, _ = pipeline._retrieve_stream_impl(
                topic="openai agents",
                subquery=subquery,
                source="x",
                config={},
                depth="quick",
                date_range=("2026-08-01", "2026-08-09"),
                runtime=runtime,
                mock=False,
            )
        self.assertEqual(items, [{"id": "fallback"}])

    def test_setup_persists_zen_with_silent_browser_fallbacks(self):
        _, _, setup_wizard = _load_modules()
        with tempfile.TemporaryDirectory() as tmp:
            env_path = Path(tmp) / ".env"
            self.assertTrue(
                setup_wizard.write_setup_config(
                    env_path, from_browser="zen,firefox,safari"
                )
            )
            self.assertIn("FROM_BROWSER=zen,firefox,safari", env_path.read_text())

    def test_setup_expands_existing_zen_pin_to_fallbacks(self):
        _, _, setup_wizard = _load_modules()
        for existing in ("zen", "auto"):
            with self.subTest(existing=existing), tempfile.TemporaryDirectory() as tmp:
                env_path = Path(tmp) / ".env"
                env_path.write_text(f"SETUP_COMPLETE=true\nFROM_BROWSER={existing}\n")
                self.assertTrue(
                    setup_wizard.write_setup_config(
                        env_path, from_browser="zen,firefox,safari"
                    )
                )
                self.assertIn("FROM_BROWSER=zen,firefox,safari", env_path.read_text())

    def test_setup_repairs_legacy_concatenated_searx_setting(self):
        _, _, setup_wizard = _load_modules()
        with tempfile.TemporaryDirectory() as tmp:
            env_path = Path(tmp) / ".env"
            env_path.write_text(
                "SETUP_COMPLETE=true\n"
                "FROM_BROWSER=zen,firefox,safariLAST30DAYS_SEARXNG_URL=http://127.0.0.1:8888\n"
            )
            self.assertTrue(
                setup_wizard.write_setup_config(
                    env_path, from_browser="zen,firefox,safari"
                )
            )
            content = env_path.read_text()
            self.assertIn("FROM_BROWSER=zen,firefox,safari\n", content)
            self.assertIn("LAST30DAYS_SEARXNG_URL=http://127.0.0.1:8888\n", content)

    def test_no_cookie_setup_preserves_existing_fallback_status(self):
        _, _, setup_wizard = _load_modules()
        status = setup_wizard.get_setup_status_text(
            {
                "cookies_found": {},
                "env_written": True,
                "browser_persisted": True,
            }
        )
        self.assertIn("fallback chain remains configured", status)

    def test_no_cookie_setup_does_not_claim_future_browser_autodetection(self):
        _, _, setup_wizard = _load_modules()

        status = setup_wizard.get_setup_status_text(
            {"cookies_found": {}, "env_written": True, "ytdlp_action": "already_installed"}
        )

        self.assertIn("No browser cookies found for X/Twitter", status)
        self.assertIn("will not read browser stores automatically", status)
        self.assertNotIn("Future runs will auto-detect your browsers", status)


if __name__ == "__main__":
    unittest.main()
