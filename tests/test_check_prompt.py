import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from check_prompt import check_text  # noqa: E402

FULL = """### Segment 1 — test (0-5s)
- 年龄 age: 26
- 机位 camera: fixed
- 焦段 focal: 35mm
- 光线 lighting: warm
- 微表情 micro-expression: smile
- 字幕 subtitle: hi
- 负面 negative: no text
"""

MISSING = """### Segment 1 — test (0-5s)
- 机位 camera: fixed
- 字幕 subtitle: hi
"""


class CheckPromptTest(unittest.TestCase):
    def test_full_segment_passes(self):
        count, problems = check_text(FULL)
        self.assertEqual(count, 1)
        self.assertEqual(problems, [])

    def test_missing_fields_flagged(self):
        count, problems = check_text(MISSING)
        self.assertEqual(count, 1)
        self.assertEqual(len(problems), 1)
        self.assertIn("age", problems[0][1])
        self.assertIn("negative", problems[0][1])

    def test_no_segments(self):
        count, problems = check_text("just prose, no blocks")
        self.assertEqual(count, 0)
        self.assertEqual(problems, [])

    def test_sample_chapter_complete(self):
        path = os.path.join(os.path.dirname(__file__), "..",
                            "sample", "01-urban-romance.md")
        with open(path, encoding="utf-8") as fh:
            count, problems = check_text(fh.read())
        self.assertEqual(count, 6)
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
