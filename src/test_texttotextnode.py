import unittest
from textnode import TextNode, TextType
from texttotextnodes import text_to_textnodes

class test(unittest.TestCase):
    def test(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        self.assertEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ]
            ,text_to_textnodes(text)
            )
    def test2(self):
        text = "This is simple _text_ that randomizes [link](https://boot.dev) ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) to get `better` **results**"
        self.assertEqual(
            [
                TextNode("This is simple ", TextType.TEXT),
                TextNode("text", TextType.ITALIC),
                TextNode(" that randomizes ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" to get ", TextType.TEXT),
                TextNode("better", TextType.CODE),
                TextNode("results", TextType.BOLD)
            ]
            ,text_to_textnodes(text)
        )

if __name__ == "__main__":
    unittest.main()