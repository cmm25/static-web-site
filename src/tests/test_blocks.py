import unittest

from src.blocks.mark_blocks import *
from src.blocks.mark_html import *
from src.blocks.block import *

class TestMarkNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
                    This is **bolded** paragraph

                    This is another paragraph with _italic_ text and `code` here
                    This is the same paragraph on a new line

                    - This is a list
                    - with items
                    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    def test_block_to_block_type(self):

        # HEADINGS
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("## Heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### Heading"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("####### Heading"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("#Heading"), BlockType.PARAGRAPH)

        # CODE BLOCKS
        self.assertEqual(block_to_block_type("```\nprint('Hello')\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("```\nprint('Hello')\nprint('World')\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("```python\nprint('Hello')\n```"), BlockType.PARAGRAPH)

        # QUOTE BLOCKS
        self.assertEqual(block_to_block_type("> First quote\n> Second quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("> First quote\n>Second quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("> First quote\nSecond quote"), BlockType.PARAGRAPH)

        # UNORDERED LISTS
        self.assertEqual(block_to_block_type("- First\n- Second"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("- Apple\n- Mango\n- Orange"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("- First\nSecond"), BlockType.PARAGRAPH)

        # ORDERED LISTS
        self.assertEqual(block_to_block_type("1. First\n2. Second"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("1. First\n2. Second\n3. Third"), BlockType.ORDERED_LIST)
        self.assertEqual(block_to_block_type("2. First\n3. Second"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("1. First\n3. Second"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("1. First\n2.Second"), BlockType.PARAGRAPH)

        # PARAGRAPHS
        self.assertEqual(block_to_block_type("This is a paragraph"), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type("This is a paragraph\nwith another line"), BlockType.PARAGRAPH)
    def test_paragraphs(self):
        md = """
    This is **bolded** paragraph
    text in a p
    tag here

    This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
    ```
    This is text that _should_ remain
    the **same** even with inline stuff
    ```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )