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

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

    def test_text2(self):
        node = TextNode("This is a bold node", TextType.BOLD)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a bold node")

    def test_text3(self):
        node = TextNode("This is a italic node", TextType.ITALIC)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a italic node")

    def test_text4(self):
        node = TextNode("This is a code node", TextType.CODE)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a code node")

    def test_text5(self):
        node = TextNode("This is a link node", TextType.LINK, "ooo.ooo.ooo")
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a link node")
        self.assertEqual(html_node.props_to_html(), ' href="ooo.ooo.ooo"')

    def test_text6(self):
        node = TextNode("This is a image node", TextType.IMAGE, "ooo.ooo.ooo")
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props_to_html(), ' src="ooo.ooo.ooo" alt="This is a image node"')

if __name__ == "__main__":
    unittest.main()