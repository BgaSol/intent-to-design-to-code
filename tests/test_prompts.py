"""Freeze the author's eight original prompts, including punctuation and spaces."""

import hashlib
import re
import unittest
from pathlib import Path


WORKFLOW = (
    Path(__file__).resolve().parents[1]
    / "skills/intent-to-design-to-code/references/workflow.md"
)
EXPECTED_HASHES = {
    "purpose": "b5874794d4bc3b22f3223836dc1ff5f3f498757c0041e9903e1019ead1239ef8",
    "trace": "d229b2ec35ebd767cc49bb6a812a4447459815321dfcb225710981c26c846869",
    "decision": "d12c7982f8a5c915dcdf747cf0083e7710c0a7af01830f6b76c5ea48c6f24664",
    "user-design": "6e5721519b7815ee35e4fd8eab19ad5918da685a6f38503097c65882dc504839",
    "program-design": "61a875378e1a902bd519e482c0a179ea25a82d73d51cc74bbae59e0b54f9788d",
    "code": "3d1946d3d3f2d5803dc333eb36e030c22e8a671aace3fcb41a2b03fde7b1a4a7",
    "review": "4d2483763cc0df56bb4c54a89aaf6115dc7a07510e0a7d8103f1002186e8ee58",
    "action": "3f51ea86134db18a09a16f0e97c36c04f00853a318a95b91e140e51ceb5a93cc",
}


class OriginalPromptsTest(unittest.TestCase):
    def test_original_prompts_are_unchanged(self):
        sections = re.findall(
            r"^## ([a-z-]+) · [^\n]+\n\n```text\n(.*?)\n```",
            WORKFLOW.read_text(encoding="utf-8"),
            flags=re.MULTILINE | re.DOTALL,
        )
        self.assertEqual(len(sections), len(EXPECTED_HASHES))
        self.assertEqual({stage for stage, _ in sections}, set(EXPECTED_HASHES))
        for stage, prompt in sections:
            with self.subTest(stage=stage):
                self.assertEqual(
                    hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
                    EXPECTED_HASHES[stage],
                    "Original prompt changed, including punctuation or whitespace",
                )


if __name__ == "__main__":
    unittest.main()
