
from .mark_blocks import *
from .block import *
from src.nodes.htmlnode import *
from src.nodes.textnode import *
from src.nodes.text_textnodes import *


def text_to_children(text):
    text_nodes = text_to_textnodes(text)

    html_nodes = []

    for text_node in text_nodes:
        html_node = text_node_to_html_node(text_node)
        html_nodes.append(html_node)

    return html_nodes


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    nodes = []

    for block in blocks:
        match block_to_block_type(block):

            case BlockType.PARAGRAPH:
                text = block.replace("\n", " ")
                html = ParentNode("p", text_to_children(text))

            case BlockType.HEADING:
                level = len(block.split(" ")[0])
                text = block[level + 1:]
                html = ParentNode(f"h{level}", text_to_children(text))

            case BlockType.CODE:
                code_text = block[4:-3]
                text_node = TextNode(code_text, TextType.TEXT)
                code_html = text_node_to_html_node(text_node)

                html = ParentNode("pre", [
                    ParentNode("code", [code_html])
                ])

            case BlockType.QUOTE:
                lines = block.split("\n")
                text = "\n".join(line[1:].lstrip() for line in lines)
                html = ParentNode("blockquote", text_to_children(text))

            case BlockType.UNORDERED_LIST:
                items = []

                for line in block.split("\n"):
                    text = line[2:]
                    items.append(
                        ParentNode("li", text_to_children(text))
                    )

                html = ParentNode("ul", items)

            case BlockType.ORDERED_LIST:
                items = []

                for line in block.split("\n"):
                    text = line.split(". ", 1)[1]
                    items.append(
                        ParentNode("li", text_to_children(text))
                    )

                html = ParentNode("ol", items)

        nodes.append(html)

    return ParentNode("div", nodes)
