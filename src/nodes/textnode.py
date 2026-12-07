from enum import Enum
from .htmlnode import *

class TextType(Enum):
    TEXT="text"
    BOLD ="**Bold text**"
    ITALIC ="_Italic text_"
    CODE ="`Code text`"
    LINK ="[anchor text](url)"
    IMAGE ="![alt text](url)"


class TextNode:

    def __init__(self,text,enum_cls:type[Enum],url=None):
        self.text= text
        self.text_type=enum_cls
        self.url=url

    def __eq__(self,other):
        return( self.text_type == other.text_type and
            self.text == other.text and self.url == other.url        
        )
    
    def __repr__(self):
        return f"TextNode({self.text, self.text_type, self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if not isinstance(text_node.text_type, TextType):
        raise Exception("Should be an enum member ")
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode("b", text_node.text)
        case TextType.ITALIC:
            return LeafNode("i", text_node.text)
        case TextType.CODE:
            return LeafNode("code", text_node.text)
        case TextType.LINK:
            return LeafNode("a", text_node.text, {"href":text_node.url})
        case TextType.IMAGE:
            return LeafNode("img",None,{"src":text_node.url,"alt":text_node.text})
        case _:
            raise ValueError("Invalid text type")