import unittest
from extract_markdown import *

def test_extract_markdown_images(self):
    matches = extract_markdown_images(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
    )
    self.assertEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

def test_extract_markdown_links(self):
    matches = extract_markdown_links(
        "This is text with a [link](https://www.example.com)"
    )
    self.assertEqual([("link", "https://www.example.com")], matches)

def test_extract_title(self):
    title = extract_title("# Hello")
    self.assertEqual("Hello", title)

    with self.assertRaises(ValueError):
        extract_title("No title here")