from src.nodes.textnode import *
import re
def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result: list[TextNode]=[]
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            result.append(node)
            continue
        sentence = node.text
        print(sentence)
        first = sentence.find(delimiter)
        if first == -1:
            result.append(node)
            continue
        second = sentence.find(delimiter, first+len(delimiter))

        if second == -1:
            raise Exception("Closing delimiter missing")
        result.extend([TextNode(sentence[0:first], TextType.TEXT),
                        TextNode(sentence[first+len(delimiter):second], text_type), TextNode(sentence[second+len(delimiter):], TextType.TEXT)])
        print(result)
    return result
def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode]=[]
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        sentence = node.text
        result = extract_markdown_links(sentence)
        current_position=0
        for link_text, url in result:
            first = sentence.find(f"[{link_text}]", current_position)
            last = sentence.find(")", first) + 1

            if current_position < first:
                new_nodes.append(
                    TextNode(sentence[current_position:first], TextType.TEXT)
                )

            new_nodes.append(
                TextNode(link_text, TextType.LINK, url)
            )

            current_position = last
        if current_position < len(sentence):
            new_nodes.append(
            TextNode(sentence[current_position:], TextType.TEXT))
    print(new_nodes)
    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes:list[TextNode]=[]
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
        sentence = node.text
        result = extract_markdown_images(sentence)
        current_position =0
        for image_text, link in result:
            first = sentence.find(f"![{image_text}]", current_position)
            last = sentence.find(f")",first)+1

            if current_position< first:
                new_nodes.append(TextNode(sentence[current_position:first], TextType.TEXT))
            
            new_nodes.append(TextNode(image_text, TextType.IMAGE,link))

            current_position = last

        if current_position < len(sentence):
            new_nodes.append(
            TextNode(sentence[current_position:], TextType.TEXT))
    return new_nodes



        
def extract_markdown_images(text)->list[tuple]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text)->list[tuple]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


