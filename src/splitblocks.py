def markdown_to_blocks(markdown):
    result = []
    markdown_split = markdown.split('\n\n')
    for m in markdown_split:
        m_strip = m.strip()
        if m_strip != '':
            result.append(m_strip)
    return result