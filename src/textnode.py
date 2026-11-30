from enum import Enum

class TextType(Enum):
    BOLD ="**Bold text**"
    ITALIC ="_Italic text_"
    CODE ="`Code text`"
    LINK ="[anchor text](url)"
    IMAGES ="![alt text](url)"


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