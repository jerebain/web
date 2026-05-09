import unittest
from extracttitle import extract_title

class Testextracttitle(unittest.TestCase):
    def test_1(self):
        markdown = "# Hello"
        self.assertEqual(extract_title(markdown), "Hello")

    def test_2(self):
        markdown = "## Header \n\n # Header 2"
        self.assertEqual(extract_title(markdown), "Header 2")

    def test_3(self):
        markdown = "### No Title"
        with self.assertRaises(Exception):
            extract_title(markdown)

    def test_4(self):
        markdown = "#    More White Space    "
        self.assertEqual(extract_title(markdown), "More White Space")

if __name__ == "__main__":
    unittest.main()