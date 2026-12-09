from textnode import TextNode, TextType
from extract_markdown import extract_markdown_images, extract_markdown_links

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        split_text = node.text.split(delimiter)
        if len(split_text)%2 == 0:
            raise Exception("Error: Invalid number of delimiters in text node!")
        for i in range(len(split_text)):
            if split_text[i] == "":
                continue
            elif i%2 == 0:
                new_nodes.append(TextNode(split_text[i], TextType.TEXT))
            else:
                new_nodes.append(TextNode(split_text[i], text_type))
    return new_nodes

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        if not images:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for alt_text, image_url in images:
            # Split the text at the image syntax
            parts = remaining_text.split(f"![{alt_text}]({image_url})", 1)
            # Add the text before the image as a TEXT node
            if parts[0]:
                new_nodes.append(TextNode(parts[0], TextType.TEXT))
            # Add the image as an IMAGE node
            new_nodes.append(TextNode(alt_text, TextType.IMAGE, image_url))
            # Update the remaining text to be processed
            remaining_text = parts[1] if len(parts) > 1 else ""
        # Add any remaining text after the last image as a TEXT node
        if remaining_text:
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        if not links:
            new_nodes.append(node)
            continue
        remaining_text = node.text
        for link_text, link_url in links:
            # Split the text at the link syntax
            parts = remaining_text.split(f"[{link_text}]({link_url})", 1)
            # Add the text before the link as a TEXT node
            if parts[0]:
                new_nodes.append(TextNode(parts[0], TextType.TEXT))
            # Add the link as a LINK node
            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
            # Update the remaining text to be processed
            remaining_text = parts[1] if len(parts) > 1 else ""
        # Add any remaining text after the last link as a TEXT node
        if remaining_text:
            new_nodes.append(TextNode(remaining_text, TextType.TEXT))
    return new_nodes