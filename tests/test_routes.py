"""Preserve the ten edges in the user's original workflow diagram."""

import re
import unittest
from pathlib import Path


WORKFLOW = Path(__file__).resolve().parents[1] / "skills/intent-to-design-to-code/references/workflow.md"
ORIGINAL_EDGES = {
    ("purpose", "user-design"),
    ("purpose", "program-design"),
    ("trace", "decision"),
    ("trace", "review"),
    ("decision", "user-design"),
    ("decision", "program-design"),
    ("decision", "code"),
    ("user-design", "code"),
    ("program-design", "code"),
    ("code", "action"),
}


class RoutesTest(unittest.TestCase):
    def test_original_workflow_edges(self):
        edges = re.findall(
            r"^\| ([a-z][a-z-]*) \| ([a-z][a-z-]*) \|",
            WORKFLOW.read_text(encoding="utf-8"),
            flags=re.MULTILINE,
        )
        self.assertEqual(len(edges), len(ORIGINAL_EDGES))
        self.assertEqual(set(edges), ORIGINAL_EDGES)


if __name__ == "__main__":
    unittest.main()
