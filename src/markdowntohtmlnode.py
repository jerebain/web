from htmlnode import HTMLNode, LeafNode, ParentNode
from splitblocks import markdown_to_blocks
from blocktypes import BlockType, block_to_block_type

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    nodes = []
    for b in blocks:
        block_type = block_to_block_type(b)
        if block_type == BlockType.QUOTE:
            bb = b.split('>', maxsplit=1)
            value = bb[1].strip()
            html = HTMLNode("blockquote", value, text_to_children(value))
        elif block_type == BlockType.UNORDERED_LIST:
            bb = b.split

from texttotextnodes import text_to_textnodes
from textnode import TextNode, TextType

def text_to_children(text):
    node = text_to_textnodes(text)
    list = []
    for n in node:
        no = TextNode.text_node_to_html_node(n)
        list.append(no)
    return list