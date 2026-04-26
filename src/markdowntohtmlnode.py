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
            v = b.strip("` ")
            value = v.split('\n', maxsplit = 1)
            c = TextNode(value[1], TextType.CODE)
            child = TextNode.text_node_to_html_node(c)
            html = ParentNode("pre", [child])
            nodes.append(html)
        elif block_type == BlockType.HEADING:
            value = b.split(" ", maxsplit = 1)
            html = ParentNode(heading_number(b), text_to_children(value[1]))
            nodes.append(html)
        else:
            v = b.split('\n')
            value = ' '.join(v)
            html = ParentNode("p", text_to_children(value))
            nodes.append(html)

    return ParentNode("div", nodes)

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
    quotes = text.split('\n')
    quote = ""
    for q in quotes:
        qq = q.lstrip("> ")
        quote += f"{qq} "
    return quote.strip()

def unordered_list_to_text(text):
    unord = text.split('\n')
    list_text = []
    for l in unord:
        node = ParentNode("li", text_to_children(l.lstrip("- ")))
        list_text.append(node)
    return list_text

def ordered_list_to_text(text):
    ord = text.split("\n")
    list_text = []
    for o in ord:
        oo = o.split(". ", maxsplit = 1)
        node = ParentNode("li", text_to_children(oo[1]))
        list_text.append(node)
    return list_text

def heading_number(text):
    count = 0
    for h in text:
        if h == "#":
            count += 1
    return f"h{count}"