from textnode import TextType, TextNode

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_node = []
    for n in old_nodes:
        if n.text_type != TextType.TEXT:
           new_node.append(n)
           continue
        new_node_split = n.text.split(delimiter)
        if len(new_node_split) % 2 == 0:
            raise Exception("that is invalid Markdown syntax")
        for s in range(len(new_node_split)):
            if new_node_split[s].strip() == "":
                continue
            elif s % 2 == 0:
                new_node.append(TextNode(new_node_split[s], TextType.TEXT))
            else:
                new_node.append(TextNode(new_node_split[s], text_type))
    return new_node