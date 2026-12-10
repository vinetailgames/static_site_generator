from textnode import TextNode, TextType
from copy_directory import copy_directory
from generate_page import generate_pages_recursive
import sys

def main():
    # copy the contents of the static directory to the output directory
    copy_directory("static", "docs")
    # Use the sys.argv to grab the first CLI argument and save it as the basepath
    # If one isn't provided, default to /
    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"
    # Pass the basepath to the generate_pages_recursive function
    generate_pages_recursive("content", "template.html", "docs", basepath=basepath)

main()