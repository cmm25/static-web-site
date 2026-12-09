from nodes.textnode import TextNode
from blocks.mark_html import *
from copy import *

def main():
    dummy = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    print(dummy)

    copy("static","public")
    generate_page("content/index.md","template.html","public/index.html")

def extract_title(markdown):
    with open(markdown, "r")as f:
        text = f.read()
        if text.startswith("# "):
            title = text.split("\n")[0].strip("#").strip()
            return(title)
        else:
            raise ValueError("No title found")

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path } using {template_path}.")
    with open(from_path,"r") as f:
        text_from = f.read()
    with open(template_path,"r") as f:
        text_template = f.read()

    content= markdown_to_html_node(text_from).to_html()
    title = extract_title(from_path)
    text_template= text_template.replace("{{ Title }}", title)
    text_template= text_template.replace("{{ Content }}", content)

    dest_folder = os.path.dirname(dest_path)
    if dest_folder:
        os.makedirs(dest_folder, exist_ok= True)
    with open(dest_path,"w") as f:
        f.write(text_template)

if __name__ == "__main__":
    main()