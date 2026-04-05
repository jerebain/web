import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node1 = HTMLNode("p", "test", ["child1", "child2"], { })
        self.assertEqual(node1.props_to_html(), "")
    
    def test_props_to_html2(self):
        node2_attributes = {
        "hreg": "https://ooo.oooo.ooo",
        "target": "test",
    }
        node2 = HTMLNode("a", "link", None, node2_attributes)
        self.assertEqual(node2.props_to_html(), ' hreg="https://ooo.oooo.ooo" target="test"')
    
    def test_not_props(self):
        node3 = HTMLNode(None, "text")
        self.assertNotEqual(node3.props_to_html(), 'hreg="ooo.oo.ooo"')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "yep")
        self.assertEqual(node.to_html(), "<a>yep</a>")

    def test_leaf_to_html_b(self):
        node = LeafNode("b", "yep")
        self.assertEqual(node.to_html(), "<b>yep</b>")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

if __name__ == "__main__":
    unittest.main()