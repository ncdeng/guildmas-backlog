#!/usr/bin/env python3
"""Tests for giftlist."""
import os
import tempfile
import unittest

import giftlist

HERE = os.path.dirname(os.path.abspath(__file__))


class LoadGiftsTest(unittest.TestCase):
    def _write(self, text):
        fd, path = tempfile.mkstemp(suffix=".txt")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        self.addCleanup(os.remove, path)
        return path

    def test_skips_comments_and_blank_lines(self):
        path = self._write(
            "# a comment\n"
            "\n"
            "  # indented comment\n"
            "   \n"
            "toy train\n"
        )
        self.assertEqual(giftlist.load_gifts(path), ["toy train"])

    def test_keeps_real_gifts_in_order(self):
        path = self._write(
            "wool scarf\n"
            "# comment\n"
            "gingerbread kit\n"
            "\n"
            "toy train\n"
        )
        self.assertEqual(
            giftlist.load_gifts(path),
            ["wool scarf", "gingerbread kit", "toy train"],
        )

    def test_total_counts_only_real_gifts(self):
        path = self._write(
            "# Gifts\n"
            "wool scarf\n"
            "\n"
            "gingerbread kit\n"
            "# note\n"
            "toy train\n"
        )
        output = giftlist.format_list(giftlist.load_gifts(path))
        lines = output.splitlines()
        self.assertEqual(lines[-1], "Total: 3 gift(s)")
        self.assertEqual(
            lines[:-1],
            ["1. wool scarf", "2. gingerbread kit", "3. toy train"],
        )

    def test_repo_gifts_file(self):
        gifts = giftlist.load_gifts(os.path.join(HERE, "gifts.txt"))
        self.assertEqual(
            gifts, ["wool scarf for grandma", "gingerbread kit", "toy train"]
        )
        output = giftlist.format_list(gifts)
        self.assertTrue(output.endswith("Total: 3 gift(s)"))


if __name__ == "__main__":
    unittest.main()
