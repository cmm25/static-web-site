
class HTMLNode:
    def __init__(
        self,
        tag: str | None = None,
        value: str | None = None,
        children: list["HTMLNode"] | None = None,
        props: dict[str, str] | None = None,
    ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()
    
    def props_to_html(self):
        if self.props is None:
            return ""
        result=""
        for key in self.props:
            result= result+f' {key}="{self.props[key]}"'
        
        return result
    
    def __repr__(self):
        return f"HTMLNode {self.tag, self.value, self.children, self.props}"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, props=props)
    
    def to_html(self):
        if self.value is None:
            print(self.tag, self.props)
            raise ValueError()
        if self.tag is None:
            return f"{self.value}"
        
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
    
    def __repr__(self):
        return f"LeafNode {self.tag, self.value, self.props}"

class ParentNode(HTMLNode):
    def __init__(self,tag,children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Should have a tag")
        if self.children is None:
            raise ValueError("Should have children")
    
        return f"<{self.tag}>{''.join(child.to_html() for child in self.children)}</{self.tag}>"


