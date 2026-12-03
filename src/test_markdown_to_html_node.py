import unittest
from markdown_to_html_node import markdown_to_html_node

class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    # tests the header block in markdown_to_html_node
    def test_header(self):
        md = """
## This is a header with **bold** text and _italic_ text
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h2>This is a header with <b>bold</b> text and <i>italic</i> text</h2></div>",
        )

    # tests the code block in markdown_to_html_node
    def test_code(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    # tests the quote block in markdown_to_html_node
    def test_quote(self):
        md = """
> This is a quote with **bold** text and _italic_ text
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a quote with <b>bold</b> text and <i>italic</i> text</blockquote></div>",
        )

    # tests the unordered list block in markdown_to_html_node
    def test_unordered_list(self):
        md = """
- This is an unordered list item with **bold** text
- This is another unordered list item with _italic_ text
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is an unordered list item with <b>bold</b> text</li><li>This is another unordered list item with <i>italic</i> text</li></ul></div>",
        )

    # tests the ordered list block in markdown_to_html_node
    def test_ordered_list(self):
        md = """
1. This is an ordered list item with **bold** text
2. This is another ordered list item with _italic_ text
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>This is an ordered list item with <b>bold</b> text</li><li>This is another ordered list item with <i>italic</i> text</li></ol></div>",
        )

if __name__ == "__main__":
    unittest.main()