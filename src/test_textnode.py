import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq(self):
        node3 = TextNode("description", TextType.IMAGE, "www.im.ooo")
        node4 = TextNode("italic", TextType.ITALIC)
        self.assertNotEqual(node3, node4)

    def test_link_image(self):
        node3 = TextNode("description", TextType.IMAGE, "www.im.ooo")
        node5 = TextNode("description", TextType.LINK, "www.ooo.aaaa")
        self.assertNotEqual(node3, node5)

    def test_eq2(self):
        node4 = TextNode("italic", TextType.ITALIC)
        node6 = TextNode("italic", TextType.ITALIC)
        self.assertEqual(node4, node6)

if __name__ == "__main__":
    unittest.main()