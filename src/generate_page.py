import os
from extract_markdown import extract_title
from markdown_to_html_node import markdown_to_html_node

def generate_page(from_path, template_path, dest_path, basepath="/"):
    # Print the paths for debugging purposes
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    # Read the markdown file
    with open(from_path, 'r') as md_file:
        markdown_content = md_file.read()

    # Read the template file
    with open(template_path, 'r') as template_file:
        template_content = template_file.read()

    # Convert markdown to HTML
    html_content = markdown_to_html_node(markdown_content).to_html()

    # Extract title from markdown
    title = extract_title(markdown_content)

    # Replace placeholders in the template
    # No {{ Basepath }} placeholder in the template, so we don't need to replace it here
    full_html = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html_content)

    # After full_html is built, add two replacements. One handling href"/ and the other handles src="/
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    # Write the new HTML page to dest_path
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, 'w') as output_file:
        output_file.write(full_html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath="/"):
    for item in os.listdir(dir_path_content):
        item_path = os.path.join(dir_path_content, item)
        if os.path.isdir(item_path):
            # If it's a directory, recurse into it
            generate_pages_recursive(item_path, template_path, os.path.join(dest_dir_path, item), basepath=basepath)
        elif item.endswith('.md'):
            # If it's a markdown file, generate the corresponding HTML page
            dest_file_name = os.path.splitext(item)[0] + '.html'
            dest_file_path = os.path.join(dest_dir_path, dest_file_name)
            generate_page(item_path, template_path, dest_file_path, basepath=basepath)