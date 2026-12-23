import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(*args):
    return subprocess.run(
        [sys.executable, *args], capture_output=True, text=True, cwd=ROOT
    )


class ValidateLibraryTest(unittest.TestCase):
    def test_repository_is_valid(self):
        result = run("scripts/validate_library.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("297 distilled rules", result.stdout)

    def test_dash_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            playbook = copy / "PLAYBOOK.md"
            playbook.write_text(playbook.read_text() + "\nBad \u2014 dash.\n")
            result = run("scripts/validate_library.py", str(copy))
            self.assertEqual(result.returncode, 1)
            self.assertIn("em dash", result.stdout)


class SearchGuidesTest(unittest.TestCase):
    def test_finds_anti_jobs_rule(self):
        result = run("scripts/search_guides.py", "anti-jobs")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("spacex-xai.md", result.stdout)

    def test_source_filter(self):
        result = run("scripts/search_guides.py", "--source", "openai", "approval")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("anthropic.md", result.stdout)

    def test_no_match_exits_one(self):
        result = run("scripts/search_guides.py", "zzqqxxnomatch")
        self.assertEqual(result.returncode, 1)


class InstallSkillTest(unittest.TestCase):
    def test_dry_run_copies_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run("scripts/install_skill.py", tmp, "--dry-run")
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("would install", result.stdout)
            self.assertFalse((Path(tmp) / "ai-agent-guides").exists())

    def test_installs_into_temp_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run("scripts/install_skill.py", tmp)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            skill = Path(tmp) / "ai-agent-guides"
            self.assertTrue((skill / "SKILL.md").is_file())
            self.assertTrue((skill / "references" / "PLAYBOOK.md").is_file())
            self.assertTrue((skill / "scripts" / "search_guides.py").is_file())
            # Bundled search works from the installed skill alone.
            search = subprocess.run(
                [sys.executable, str(skill / "scripts" / "search_guides.py"), "anti-jobs"],
                capture_output=True, text=True,
            )
            self.assertEqual(search.returncode, 0, search.stdout + search.stderr)
            self.assertIn("PLAYBOOK.md", search.stdout)

    def test_refuses_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = run("scripts/install_skill.py", tmp)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            second = run("scripts/install_skill.py", tmp)
            self.assertNotEqual(second.returncode, 0)
            forced = run("scripts/install_skill.py", tmp, "--force")
            self.assertEqual(forced.returncode, 0, forced.stdout + forced.stderr)


if __name__ == "__main__":
    unittest.main()
