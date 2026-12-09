from textnode import TextNode, TextType
from copy_directory import copy_directory
from generate_page import generate_pages_recursive

def main():
    # copy the contents of the static directory to the output directory
    copy_directory("static", "public")
    # Generate pages recursively from the content directory using template.html and output them to the public directory
    generate_pages_recursive("content", "template.html", "public")

main()