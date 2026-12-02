import unittest
from textnode import *
from utility import *
from text_textnodes import *


class TestTextNode(unittest.TestCase):
    # def test_eq(self):
    #     node = TextNode("This is a text node", TextType.BOLD)
    #     node2 = TextNode("This is a text node", TextType.BOLD)
    #     node3 = TextNode("This is a text node", TextType.LINK,None)
    #     node4= TextNode("This is a text node", TextType.LINK, "https://www.markdownguide.org/cheat-sheet/")
    #     self.assertEqual(node, node2)
    #     self.assertNotEqual(node2, node3)
    #     self.assertNotEqual(node3, node4)
    #     self.assertNotEqual(node, node3)
    # def test_text(self):
    #     node = TextNode("This is a text node", TextType.TEXT)
    #     html_node = text_node_to_html_node(node)
    #     self.assertEqual(html_node.tag, None)
    #     self.assertEqual(html_node.value, "This is a text node")
    # def test_type_bold(self):
    #     node = TextNode("Hello **world** today", TextType.TEXT)
    #     old_nodes = [node]
    #     result = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
    #     self.assertEqual(result, [
    #                 TextNode("Hello ", TextType.TEXT),
    #                 TextNode("world", TextType.BOLD),
    #                 TextNode(" today", TextType.TEXT)
    #             ])
    # def test_type_italic(self):
    #     node = TextNode("Hello _world_ today", TextType.TEXT)
    #     old_nodes = [node]
    #     result = split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)
    #     self.assertEqual(result, [
    #                 TextNode("Hello ", TextType.TEXT),
    #                 TextNode("world", TextType.ITALIC),
    #                 TextNode(" today", TextType.TEXT)
    #             ])
    # #Regex Tests not only test in unnitest is assertequal assertnotequal and asserlistequal
    # def test_extract_markdown_images(self):
    #     matches = extract_markdown_images(
    #         "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
    #     )
    #     self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    # def test_split_images(self):
    #     node = TextNode(
    #         "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
    #         TextType.TEXT,
    #     )
    #     new_nodes = split_nodes_image([node])
    #     self.assertListEqual(
    #         [
    #             TextNode("This is text with an ", TextType.TEXT),
    #             TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
    #             TextNode(" and another ", TextType.TEXT),
    #             TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
    #         ],
    #         new_nodes,
    #     )  
    # def test_split_links(self):
    #     node = TextNode(
    #         "This is text with an [image](https://i.imgur.com/zjjcJKZ.png) and another [second image](https://i.imgur.com/3elNhQu.png)",
    #         TextType.TEXT,
    #     )
    #     new_nodes = split_nodes_link([node])
    #     self.assertListEqual(
    #         [
    #             TextNode("This is text with an ", TextType.TEXT),
    #             TextNode("image", TextType.LINK, "https://i.imgur.com/zjjcJKZ.png"),
    #             TextNode(" and another ", TextType.TEXT),
    #             TextNode("second image", TextType.LINK, "https://i.imgur.com/3elNhQu.png"),
    #         ],
    #         new_nodes,
    #     )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"

        result = text_to_textnodes(text)

        self.assertEqual(
            result,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )

if __name__ == "__main__":
    unittest.main()