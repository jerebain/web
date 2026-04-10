import unittest
from extractlinks import extract_markdown_images, extract_markdown_links


class Testdelimiter(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with an [link](https://ooo.oooo.ooo)"
        )
        self.assertListEqual([("link", "https://ooo.oooo.ooo")], matches)

if __name__ == "__main__":
    unittest.main()