from splitblocks import markdown_to_blocks

def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)
    for b in blocks:
        if b.startswith('# '):
            b_split = b.split('#', maxsplit = 1)
            return b_split[1].strip()
        
    raise Exception("No title found")
