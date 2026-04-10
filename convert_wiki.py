#!/usr/bin/env python3
"""Convert DokuWiki raw source files to GitHub-flavored Markdown."""

import os
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
RAW_DIR = SCRIPT_DIR / "raw"
OUTPUT_DIR = SCRIPT_DIR


def convert_dokuwiki_to_markdown(text: str, page_name: str = "") -> str:
    """Convert DokuWiki syntax to GitHub-flavored Markdown."""

    # Remove ~~NOTOC~~ and similar macros
    text = re.sub(r'~~[A-Z]+~~', '', text)

    # Process code/file blocks FIRST (protect them from further conversion)
    code_blocks = []

    def save_code_block(m):
        lang = m.group(1) or ""
        lang = lang.strip()
        content = m.group(2).strip('\n')
        placeholder = f"\x00CODEBLOCK{len(code_blocks)}\x00"
        code_blocks.append((lang, content))
        return placeholder

    # <code lang>...</code> and <file lang>...</file>
    text = re.sub(
        r'<(?:code|file)(?:\s+(\w+))?[^>]*>(.*?)</(?:code|file)>',
        save_code_block, text, flags=re.DOTALL
    )

    # Process the text line by line for some conversions, then do inline
    lines = text.split('\n')
    result_lines = []
    in_table = False
    table_header_done = False
    prev_was_table = False

    for line in lines:
        stripped = line.rstrip()

        # Headings: ====== H1 ====== -> # H1
        heading_match = re.match(r'^(\s*)(={2,6})\s*(.*?)\s*=*\s*$', stripped)
        if heading_match:
            indent = heading_match.group(1)
            equals = heading_match.group(2)
            title = heading_match.group(3).rstrip('= ')
            # DokuWiki: 6 = means H1, 5 = means H2, etc.
            level = 7 - len(equals)
            if level < 1:
                level = 1
            if level > 6:
                level = 6
            result_lines.append(f"{'#' * level} {title}")
            in_table = False
            table_header_done = False
            continue

        # Horizontal rule: ---- (4 or more dashes on its own line)
        if re.match(r'^\s*-{4,}\s*$', stripped):
            result_lines.append('---')
            in_table = False
            table_header_done = False
            continue

        # Tables: lines starting with ^ or |
        table_match = re.match(r'^[\s]*[|^]', stripped)
        if table_match:
            # Convert table row
            row = convert_table_row(stripped)
            if not in_table:
                in_table = True
                table_header_done = False

            if not table_header_done:
                result_lines.append(row)
                # Add separator after first row (header)
                col_count = row.count('|') - 1
                if col_count > 0:
                    separator = '|' + '|'.join([' --- '] * col_count) + '|'
                    result_lines.append(separator)
                table_header_done = True
            else:
                result_lines.append(row)
            continue
        else:
            in_table = False
            table_header_done = False

        # Unordered lists: leading spaces + * item
        list_match = re.match(r'^(\s{2,})\*\s*(.*)', stripped)
        if list_match:
            indent_level = (len(list_match.group(1)) // 2) - 1
            content = list_match.group(2)
            result_lines.append('  ' * indent_level + '- ' + content)
            continue

        # Ordered lists: leading spaces + - item
        olist_match = re.match(r'^(\s{2,})-\s*(.*)', stripped)
        if olist_match:
            indent_level = (len(olist_match.group(1)) // 2) - 1
            content = olist_match.group(2)
            result_lines.append('  ' * indent_level + '1. ' + content)
            continue

        # Blockquote: > at start
        quote_match = re.match(r'^(>+)\s*(.*)', stripped)
        if quote_match:
            level = len(quote_match.group(1))
            content = quote_match.group(2)
            result_lines.append('> ' * level + content)
            continue

        result_lines.append(stripped)

    text = '\n'.join(result_lines)

    # Inline conversions

    # Forced line break: \\ (at end of line or followed by space)
    text = re.sub(r'\\\\\s', '<br>', text)

    # Bold: **text** stays the same in Markdown

    # Italic: //text// -> *text*
    # Be careful not to match URLs (http://)
    text = re.sub(r'(?<!:)(?<!/)//(.+?)//', r'*\1*', text)

    # Underline: __text__ -> <u>text</u>
    text = re.sub(r'__(.+?)__', r'<u>\1</u>', text)

    # Monospace: ''text'' -> `text`
    text = re.sub(r"''(.+?)''", r'`\1`', text)

    # Strikethrough: <del>text</del> -> ~~text~~
    text = re.sub(r'<del>(.*?)</del>', r'~~\1~~', text)

    # Links: [[url|text]] -> [text](url)
    def convert_link(m):
        content = m.group(1)
        if '|' in content:
            target, label = content.split('|', 1)
        else:
            target = content
            label = content

        target = target.strip()
        label = label.strip()

        # External links (http/https/ftp)
        if re.match(r'https?://|ftp://', target):
            return f'[{label}]({target})'

        # Internal wiki links (no .md extension for GitHub wiki compatibility)
        # Replace : and / with appropriate path
        internal = target.replace(':', '/').lstrip('/')
        # Simple slug reference
        slug = internal.replace('/', '_')
        return f'[{label}]({slug})'

    text = re.sub(r'\[\[(.+?)\]\]', convert_link, text)

    # Images: {{image.png?200|caption}} -> ![caption](images/image.png)
    # Also handles trailing width="X" height="Y" after the }} braces
    def convert_image(m):
        content = m.group(1).strip()
        trailing_attrs = m.group(2) or ''

        if '|' in content:
            src, alt = content.split('|', 1)
        else:
            src = content
            alt = ''

        # Extract size from ?WxH or ?W params
        size_match = re.search(r'\?(\d+)(?:x(\d+))?', src)
        width = size_match.group(1) if size_match else None
        height = size_match.group(2) if size_match and size_match.group(2) else None

        # Remove size params from src
        src = re.sub(r'\?[\dx]+', '', src.strip())

        # Extract width/height from trailing attributes (e.g. width="59" height="14")
        if trailing_attrs:
            w_match = re.search(r'width="(\d+)"', trailing_attrs)
            h_match = re.search(r'height="(\d+)"', trailing_attrs)
            if w_match:
                width = w_match.group(1)
            if h_match:
                height = h_match.group(1)

        # Skip external URLs
        if src.strip().startswith('http'):
            if width or height:
                attrs = f' alt="{alt.strip()}"'
                if width:
                    attrs += f' width="{width}"'
                if height:
                    attrs += f' height="{height}"'
                return f'<img src="{src.strip()}"{attrs}>'
            return f'![{alt.strip()}]({src.strip()})'

        # Handle wiki media paths: strip leading :, use just the filename
        src = src.strip().lstrip(':')
        if ':' in src:
            src = src.split(':')[-1]

        if width or height:
            attrs = f' alt="{alt.strip()}"'
            if width:
                attrs += f' width="{width}"'
            if height:
                attrs += f' height="{height}"'
            return f'<img src="images/{src}"{attrs}>'
        return f'![{alt.strip()}](images/{src})'

    # Match {{...}} optionally followed by width="N" height="N" text
    text = re.sub(
        r'\{\{(.+?)\}\}((?:\s*width="[^"]*")?(?:\s*height="[^"]*")?)',
        convert_image, text
    )

    # Footnotes: ((text)) -> [^N] style or just inline
    footnote_counter = [0]
    footnotes = []

    def convert_footnote(m):
        footnote_counter[0] += 1
        n = footnote_counter[0]
        footnotes.append((n, m.group(1)))
        return f'[^{n}]'

    text = re.sub(r'\(\((.+?)\)\)', convert_footnote, text)

    # Append footnotes at the end if any
    if footnotes:
        text += '\n\n'
        for n, content in footnotes:
            text += f'[^{n}]: {content}\n'

    # Restore code blocks
    for i, (lang, content) in enumerate(code_blocks):
        placeholder = f"\x00CODEBLOCK{i}\x00"
        fence = f"```{lang}\n{content}\n```"
        text = text.replace(placeholder, fence)

    # Clean up: remove multiple blank lines (max 2)
    text = re.sub(r'\n{3,}', '\n\n', text)

    return text.strip() + '\n'


def convert_table_row(line: str) -> str:
    """Convert a DokuWiki table row to Markdown.

    DokuWiki uses ^ for header cells and | for regular cells.
    In Markdown, all cells use |, with a separator row for headers.
    """
    line = line.strip()

    # Replace ^ with | (header cells become regular cells in MD)
    # We track if this was a header row
    line = line.replace('^', '|')

    # Clean up: ensure starts and ends with |
    if not line.startswith('|'):
        line = '|' + line
    if not line.endswith('|'):
        line = line + '|'

    # Clean up spacing in cells
    cells = line.split('|')
    cleaned = []
    for cell in cells:
        cleaned.append(f' {cell.strip()} ' if cell.strip() else cell)
    line = '|'.join(cleaned)

    # Remove leading/trailing empty cells from split
    line = re.sub(r'^\|\s*\|', '|', line)
    line = re.sub(r'\|\s*\|$', '|', line)

    return line


def main():
    if not RAW_DIR.exists():
        print(f"Error: Raw directory not found: {RAW_DIR}")
        print("Run download_wiki.sh first to download the wiki pages.")
        sys.exit(1)

    txt_files = sorted(RAW_DIR.glob("*.txt"))
    if not txt_files:
        print(f"No .txt files found in {RAW_DIR}")
        sys.exit(1)

    print(f"Found {len(txt_files)} files to convert")
    converted = 0
    errors = 0

    for txt_file in txt_files:
        page_name = txt_file.stem
        out_file = OUTPUT_DIR / f"{page_name}.md"

        try:
            raw_content = txt_file.read_text(encoding='utf-8')

            # Skip empty files
            if not raw_content.strip():
                print(f"  SKIP (empty): {page_name}")
                continue

            md_content = convert_dokuwiki_to_markdown(raw_content, page_name)
            out_file.write_text(md_content, encoding='utf-8')
            converted += 1
            print(f"  OK: {page_name}.md")
        except Exception as e:
            print(f"  ERROR: {page_name}: {e}")
            errors += 1

    print(f"\nDone! Converted: {converted}, Errors: {errors}")
    print(f"Markdown files saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
