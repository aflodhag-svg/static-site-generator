import unittest
from split_delimiter import extract_title

class TestExtractTitle(unittest.TestCase):

    def test_basic_title_extraction(self):
        markdown = (
            "# Title\n\n")
        expected = "Title"
        extracted = extract_title(markdown)
        self.assertEqual(expected, extracted)

    def test_extract_title_valueerror(self):
        markdown = (
            " Title\n\n")
        with self.assertRaises(ValueError):
            extract_title(markdown)
