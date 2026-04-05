from htmlnode import HTMLNode

node2_attributes = {
    "hreg": "https://ooo.oooo.ooo",
    "target": "test",
}

node1 = HTMLNode("p", "test", [HTMLNode("child")], { })
node2 = HTMLNode("a", "link", None, node2_attributes)
node3 = HTMLNode(None, "text")

print(HTMLNode.props_to_html(node2))
print(HTMLNode.__repr__(node1))
print(HTMLNode.__repr__(node3))
print(HTMLNode.props_to_html(node1))
print(HTMLNode.props_to_html(node3))