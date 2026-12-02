"""Check that installing the skill alone preserves its referenced resources."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/intent-to-design-to-code"


class PackageTest(unittest.TestCase):
    def test_skill_references_exist_inside_installable_package(self):
        for file in SKILL.rglob("*.md"):
            for target in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf-8")):
                with self.subTest(file=file.name, target=target):
                    self.assertNotRegex(target, r"^(?:[A-Za-z]+:|/)")
                    resolved = (file.parent / target.split("#", 1)[0]).resolve()
                    self.assertTrue(resolved.is_relative_to(SKILL.resolve()))
                    self.assertTrue(resolved.is_file())

    def test_readme_local_links_exist(self):
        for target in re.findall(r"\]\(([^)]+)\)", (ROOT / "README.md").read_text(encoding="utf-8")):
            if target.startswith(("https://", "#")):
                continue
            with self.subTest(target=target):
                self.assertTrue((ROOT / target.split("#", 1)[0]).is_file())


if __name__ == "__main__":
    unittest.main()
