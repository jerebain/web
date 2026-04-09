import unittest
from textnode import TextType, TextNode
from delimiter import split_nodes_delimiter

class Testdelimiter(unittest.TestCase):
    def test1(self):
        node = TextNode("This is text with a **bold** block", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "**", TextType.BOLD), [TextNode("This is text with a ", TextType.TEXT), TextNode("bold", TextType.BOLD), TextNode(" block", TextType.TEXT)])

    def test2(self):
        node = TextNode("Hello _italic_ text", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "_", TextType.ITALIC), [TextNode("Hello ", TextType.TEXT), TextNode("italic", TextType.ITALIC), TextNode(" text", TextType.TEXT)])

    def test3(self):
        node = TextNode("Not **code** correct", TextType.TEXT)
        self.assertEqual(split_nodes_delimiter([node], "`", TextType.CODE), [TextNode("Not **code** correct", TextType.TEXT)])

    def test4(self):
        node = TextNode("Not text", TextType.BOLD)
        self.assertEqual(split_nodes_delimiter([node], "**", TextType.BOLD), [TextNode("Not text", TextType.BOLD)])

    def test5(self):
        node = TextNode("not **bold correct", TextType.TEXT)
        self.assertRaises(Exception, split_nodes_delimiter, [node], "**", TextType.BOLD)

if __name__ == "__main__":
    unittest.main()