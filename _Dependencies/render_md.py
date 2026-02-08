import sys
import os
import markdown_it

def render_markdown(md_file_path):
    if not os.path.exists(md_file_path):
        print(f"File not found: {md_file_path}")
        return

    with open(md_file_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    md = markdown_it.MarkdownIt('commonmark', {'breaks':True, 'html':True}).enable('table')
    html_content = md.render(md_content)

    # Enhanced styling for readability and clear tables
    styled_html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{os.path.basename(md_file_path)}</title>
        <style>
            body {{
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif, "Apple Color Emoji", "Segoe UI Emoji";
                line-height: 1.6;
                padding: 40px;
                max-width: 900px;
                margin: 0 auto;
                color: #24292e;
                font-size: 16px;
            }}
            h1, h2, h3 {{ border-bottom: 1px solid #eaecef; padding-bottom: 0.3em; margin-top: 24px; }}
            code {{ background-color: #f6f8fa; padding: 0.2em 0.4em; border-radius: 3px; font-family: SFMono-Regular, Consolas, "Liberation Mono", Menlo, monospace; }}
            pre {{ background-color: #f6f8fa; padding: 16px; overflow: auto; border-radius: 3px; }}
            blockquote {{ border-left: 0.25em solid #dfe2e5; color: #6a737d; padding: 0 1em; }}
            
            /* Enhanced Table Styling */
            table {{ 
                border-collapse: collapse; 
                width: 100%; 
                margin-bottom: 20px; 
                margin-top: 20px;
                box-shadow: 0 1px 3px rgba(0,0,0,0.1); 
            }}
            th, td {{ 
                padding: 12px 15px; 
                border: 1px solid #e1e4e8; 
                text-align: left; 
            }}
            th {{ 
                background-color: #f1f8ff; 
                font-weight: 600; 
                color: #24292e;
                border-bottom: 2px solid #e1e4e8;
            }}
            tr:nth-child(even) {{ background-color: #f8f8f8; }}
            tr:hover {{ background-color: #f1f1f1; }}
            a {{ color: #0366d6; text-decoration: none; }}
            a:hover {{ text-decoration: underline; }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    html_file_path = os.path.splitext(md_file_path)[0] + '.html'
    with open(html_file_path, 'w', encoding='utf-8') as f:
        f.write(styled_html)
    
    print(f"Rendered HTML to: {html_file_path}")
    return html_file_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python render_md.py <path_to_markdown_file>")
    else:
        render_markdown(sys.argv[1])
