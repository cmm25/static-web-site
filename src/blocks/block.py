from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if block.startswith("#") and 1 <= len(block.split(" ")[0]) <= 6 and block.split(" ")[0].count("#") == len(block.split(" ")[0]):
        return BlockType.HEADING

    elif block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    is_quote = is_list = is_ordered_list = True

    for line in lines:
        if not line.startswith(">"):
            is_quote = False

        if not line.startswith("- "):
            is_list = False

    for i, line in enumerate(lines):
        expected_number = i + 1

        if len(line) < 3 or not line.startswith(f"{expected_number}. "):
            is_ordered_list = False
            break

    if is_quote:
        return BlockType.QUOTE

    if is_list:
        return BlockType.UNORDERED_LIST

    if is_ordered_list:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH