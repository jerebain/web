from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST =  "ordered_list"

def block_to_block_type(block):
    heading = block.startswith(('# ', '## ', '### ', '#### ', '##### ', '###### '))
    if heading:
        return BlockType.HEADING
    code = block.startswith('```\n')
    code_end = block.endswith('```')
    if code and code_end:
        return BlockType.CODE
    lines = block.split('\n')
    quote = True
    unordered = True
    ordered = True
    count = 1
    for l in lines:
        if not l.startswith('>'):
            quote = False
        if not l.startswith('- '):
            unordered = False
        if not l.startswith(f'{count}. '):
            ordered = False
        count += 1
    if quote:
        return BlockType.QUOTE
    if unordered:
        return BlockType.UNORDERED_LIST
    if ordered:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH