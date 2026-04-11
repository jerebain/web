from textnode import TextNode,TextType
from delimiter import split_nodes_delimiter
from extractlinks import split_nodes_image, split_nodes_link

def text_to_textnodes(text):
    text_node = TextNode(text, TextType.TEXT)
    bold = split_nodes_delimiter([text_node], "**", TextType.BOLD)
    italic = split_nodes_delimiter(bold, "_", TextType.ITALIC)
    code = split_nodes_delimiter(italic, "`", TextType.CODE)
    image = split_nodes_image(code)
    link = split_nodes_link(image)
    return link