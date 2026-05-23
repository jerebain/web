import os
import pathlib
from markdowntohtmlnode import markdown_to_html_node
from htmlnode import HTMLNode
from extracttitle import extract_title

def generate_page(from_path, template_path, dest_path, base_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        markdown = f.read()
    node = markdown_to_html_node(markdown)
    html_string = node.to_html()
    title = extract_title(markdown)
    with open(template_path) as f:
        template = f.read().replace("{{ Title }}", title).replace("{{ Content }}", html_string).replace('href="/', f'href="{base_path}').replace('src="/', f'src="{base_path}')
    os.makedirs(os.path.dirname(dest_path), exist_ok= True)
    with open(dest_path, mode="w") as f:
        f.write(template)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, base_path):
    content = os.listdir(dir_path_content)
    for c in content:
        path = os.path.join(dir_path_content, c)
        dir_path = os.path.join(dest_dir_path, c)
        if os.path.isfile(path):
            p = pathlib.Path(dir_path)
            path_html_file = p.with_suffix(".html")
            generate_page(path, template_path, path_html_file, base_path)
        else:
            generate_pages_recursive(path, template_path, dir_path, base_path)