from htmlnode import HTMLNode, LeafNode, ParentNode
from splitblocks import markdown_to_blocks
from blocktypes import BlockType, block_to_block_type

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    nodes = []
    for b in blocks:
        block_type = block_to_block_type(b)
        if block_type == BlockType.QUOTE:
            value = quote_to_text(b)
            html = ParentNode("blockquote", text_to_children(value))
            nodes.append(html)
        elif block_type == BlockType.UNORDERED_LIST:
            value = unordered_list_to_text(b)
            html = ParentNode("ul", value)
            nodes.append(html)
        elif block_type == BlockType.ORDERED_LIST:
            value = ordered_list_to_text(b)
            html = ParentNode("ol", value)
            nodes.append(html)
        elif block_type == BlockType.CODE:
            value = b.strip("``` ")
            child = LeafNode("code", value)
            html = ParentNode("pre", [child])
            nodes.append(html)
    return nodes

from texttotextnodes import text_to_textnodes
from textnode import TextNode, TextType

def text_to_children(text):
    node = text_to_textnodes(text)
    list = []
    for n in node:
        no = TextNode.text_node_to_html_node(n)
        list.append(no)
    return list

def quote_to_text(text):
    quotes = text.split('>')
    quote = ""
    for q in quotes:
        qq = q.strip("\n ")
        quote += f"{qq} "
    return quote.strip()

def unordered_list_to_text(text):
    unord = text.split('- ')
    list_text = []
    for l in unord:
        node = ParentNode("li", text_to_children(l))
        list_text.append(node)
    return list_text

def ordered_list_to_text(text):
    ord = text.split("\n")