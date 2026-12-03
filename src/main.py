from textnode import TextNode, TextType
from copy_directory import copy_directory

def main():
    # copy the contents of the static directory to the output directory
    copy_directory("static", "public")

main()