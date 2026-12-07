import textwrap

def markdown_to_blocks(markdown)->list[str]:
    if isinstance(markdown, str) == False:
        return []
    if markdown == None:
        return []
    markdown = textwrap.dedent(markdown)
    blocks= markdown.split("\n\n")
    fixed = []

    for block in blocks:
        if block:
            fixed.append(block.strip())
    print(fixed)
    return fixed

