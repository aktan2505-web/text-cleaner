import unittest

from cleaner import clean_text


class CleanTextTests(unittest.TestCase):
    def test_replaces_repeated_spaces_and_tabs(self):
        self.assertEqual(clean_text("one   two\t\tthree"), "one two three")

    def test_removes_line_edge_whitespace(self):
        self.assertEqual(clean_text("  first  \n\tsecond\t "), "first\nsecond")

    def test_collapses_multiple_blank_lines(self):
        self.assertEqual(clean_text("first\n\n\n\nsecond"), "first\n\nsecond")

    def test_normalizes_line_endings(self):
        self.assertEqual(clean_text("first\r\nsecond\rthird"), "first\nsecond\nthird")

    def test_empty_input(self):
        self.assertEqual(clean_text(""), "")

    def test_preserves_single_paragraph_break(self):
        self.assertEqual(clean_text("first\n\nsecond"), "first\n\nsecond")


if __name__ == "__main__":
    unittest.main()
