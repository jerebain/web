import re
from textnode import TextNode, TextType

def extract_markdown_images(text):
    images =  re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return images

def extract_markdown_links(text):
    links = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return links

def split_nodes_image(old_nodes):
    new_node = []
    for n in old_nodes:
        if n.text_type != TextType.TEXT:
            new_node.append(n)
            continue
        if n.text == "":
            continue
        markdown = extract_markdown_images(n.text)
        if markdown == []:
            new_node.append(n)
            continue
        original = n.text
        for m in markdown:
            alt, link = m
            sections = original.split(f"![{alt}]({link})", 1)
            past = sections[0]
            new_node.append(TextNode(past, TextType.TEXT))
            new_node.append(TextNode(alt, TextType.IMAGE, link))
            original = sections[1]
        if original.strip() != "":
            new_node.append(TextNode(original, TextType.TEXT))
    return new_node

def split_nodes_link(old_nodes):
    new_node = []
    for n in old_nodes:
        if n.text_type != TextType.TEXT:
            new_node.append(n)
            continue
        markdown = extract_markdown_links(n.text)
        if markdown == []:
            new_node.append(n)
            continue
        original = n.text
        for m in markdown:
            alt, link = m
            sections = original.split(f"[{alt}]({link})", 1)
            past = sections[0]
            new_node.append(TextNode(past, TextType.TEXT))
            new_node.append(TextNode(alt, TextType.LINK, link))
            original = sections[1]
        if original.strip() != "":
            new_node.append(TextNode(original, TextType.TEXT))
    return new_node