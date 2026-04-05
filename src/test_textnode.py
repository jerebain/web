import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        node3 = TextNode("description", TextType.IMAGE, "www.im.ooo")
        node4 = TextNode("italic", TextType.ITALIC)
        node5 = TextNode("description", TextType.LINK, "www.ooo.aaaa")
        node6 = TextNode("italic", TextType.ITALIC)
        self.assertEqual(node, node2)
        self.assertEqual(node4, node6)
        self.assertNotEqual(node3, node4)
        self.assertNotEqual(node2, node5)
        self.assertNotEqual(node3, node5)


if __name__ == "__main__":
    unittest.main()