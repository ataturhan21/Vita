"""Dependabot reads 1 plain Python range; an "or" range stops its graph run."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_value(file_name, key):
    text = (ROOT / file_name).read_text(encoding="utf-8")
    return re.search(rf'^{key} = "([^"]+)"$', text, re.MULTILINE).group(1)


class PythonRangeTest(unittest.TestCase):
    def test_range_is_plain(self):
        self.assertNotIn("||", read_value("pyproject.toml", "python"))

    def test_lock_file_has_the_same_range(self):
        # Packages list theirs as 'python-versions = "..."' too: use [metadata].
        lock = (ROOT / "poetry.lock").read_text(encoding="utf-8")
        metadata = lock.split("\n[metadata]\n", 1)[1]
        locked = re.search(r'^python-versions = "([^"]+)"$', metadata, re.M)
        self.assertEqual(
            read_value("pyproject.toml", "python"), locked.group(1)
        )


if __name__ == "__main__":
    unittest.main()
