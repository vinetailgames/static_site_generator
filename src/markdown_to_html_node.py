from markdown_to_blocks import markdown_to_blocks
from block_type import BlockType, block_to_block_type
from htmlnode import LeafNode, ParentNode
from text_to_textnodes import text_to_textnodes
from textnode import text_node_to_html_node
from textnode import TextNode, TextType

def text_to_children(text):
    textnodes = text_to_textnodes(text)
    children = []
    for textnode in textnodes:
        children.append(text_node_to_html_node(textnode))
    return children


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    html_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        # Convert the block to a list of TextNode objects
        # Paragraph, Header, Code, Quote, Unordered List, Ordered List
        if block_type == BlockType.PARAGRAPH:
            one_line = block.replace("\n", " ")
            text_children = text_to_children(one_line)
            html_node = ParentNode(tag="p", children=text_children)
        elif block_type == BlockType.HEADER:
            one_line = block.replace("\n", " ")
            #count the '#' characters at the beginning of the line
            header_level = 0
            for char in one_line:
                if char == "#":
                    header_level += 1
                else:
                    break
            #remove the '#' characters and the space after them from the beginning of the line
            one_line = one_line[header_level + 1:]
            text_children = text_to_children(one_line)
            html_node = ParentNode(tag=f"h{header_level}", children=text_children)
        elif block_type == BlockType.CODE:
            #It should not do any inline markdown parsing of its children
            #Manually make a textnode and use text_node_to_html_node
            code_text = block[4:-3]  # Remove the ```\n from the beginning and end of the block
            code_children = [text_node_to_html_node(TextNode(code_text, TextType.CODE))]
            html_node = ParentNode(tag="pre", children=code_children)
        elif block_type == BlockType.QUOTE:
            lines = block.split("\n")
            new_lines = []
            for line in lines:
                new_lines.append(line.lstrip("> ").rstrip())
            quote_text = "\n".join(new_lines)
            text_children = text_to_children(quote_text)
            html_node = ParentNode(tag="blockquote", children=text_children)
        elif block_type == BlockType.UNORDERED_LIST:
            list_items = block.split("\n")
            list_children = []
            for item in list_items:
                item_text = item[2:]  # Remove the "- " from the beginning of the line
                text_children = text_to_children(item_text)
                list_children.append(ParentNode(tag="li", children=text_children))
            html_node = ParentNode(tag="ul", children=list_children)
        elif block_type == BlockType.ORDERED_LIST:
            list_items = block.split("\n")
            list_children = []
            for item in list_items:
                item_text = item[3:]  # Remove the "1. " from the beginning of the line
                text_children = text_to_children(item_text)
                list_children.append(ParentNode(tag="li", children=text_children))
            html_node = ParentNode(tag="ol", children=list_children)
        else:
            raise Exception(f"Error: Unknown block type {block_type}!")
        html_nodes.append(html_node)
    return ParentNode(tag="div", children=html_nodes)
            