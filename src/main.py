from textnode import TextNode, TextType
from copy_directory import copy_directory
from generate_page import generate_page

def main():
    # copy the contents of the static directory to the output directory
    copy_directory("static", "public")
    # Generate a page from content/index.md using template.html and output it to public/index.html
    generate_page("content/index.md", "template.html", "public/index.html")

main()