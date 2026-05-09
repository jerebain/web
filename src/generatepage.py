import os
from markdowntohtmlnode import markdown_to_html_node
from htmlnode import HTMLNode
from extracttitle import extract_title

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        markdown = f.read()
    node = markdown_to_html_node(markdown)
    html_string = node.to_html()
    title = extract_title(markdown)
    with open(template_path) as f:
        template = f.read().replace("{{ Title }}", title).replace("{{ Content }}", html_string)
    os.makedirs(os.path.dirname(dest_path), exist_ok= True)
    with open(dest_path, mode="w") as f:
        f.write(template)