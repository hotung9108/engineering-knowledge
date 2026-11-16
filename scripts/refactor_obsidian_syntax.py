"""
Refactor Obsidian Syntax across the Engineering Knowledge Base.
- Converts raw <details><summary> tags into native Obsidian collapsible callouts:
  > [!NOTE]- Vietnamese Translation
- Strips cartoonish emojis from headings and metadata for Luxury Minimalist standard.
- Synthesizes standardized YAML Frontmatter for files lacking it.
- Normalizes internal markdown relative links to Obsidian wikilinks.
"""

import os
import re
import sys

EMOJI_PATTERN = re.compile(
    r'[\U00010000-\U0010ffff]|[\u2600-\u27bf]|[\u2300-\u23ff]|[\u2b50-\u2b55]|[\ufe00-\ufe0f]',
    flags=re.UNICODE
)

def clean_emojis(text: str) -> str:
    # Strip emojis and double spaces left behind
    cleaned = EMOJI_PATTERN.sub('', text)
    cleaned = re.sub(r' +', ' ', cleaned)
    return cleaned

def convert_details_to_callout(content: str) -> str:
    def repl(match):
        raw_summary = match.group(1).strip()
        body = match.group(2).strip()
        
        # Determine Title
        clean_summary = clean_emojis(raw_summary)
        clean_summary = re.sub(r'<[^>]+>', '', clean_summary).strip()
        
        title = 'Vietnamese Translation'
        if 'Executive Summary' in clean_summary:
            title = 'Vietnamese Translation — Executive Summary'
        elif 'Metadata' in clean_summary:
            title = 'Vietnamese Translation — Metadata'
        elif 'Context' in clean_summary:
            title = 'Vietnamese Translation — Context'
            
        # Clean body
        body = re.sub(r'^\s*<br\s*/?>\s*', '', body, flags=re.MULTILINE)
        body = re.sub(r'\s*<br\s*/?>\s*$', '', body, flags=re.MULTILINE)
        
        lines = body.splitlines()
        
        # Check if lines have leading > (from previous blockquote style)
        non_empty = [l.strip() for l in lines if l.strip()]
        if non_empty and all(l.startswith('>') for l in non_empty):
            stripped_lines = []
            for l in lines:
                l_str = l.strip()
                if l_str.startswith('>'):
                    stripped_lines.append(re.sub(r'^\s*>\s?', '', l))
                else:
                    stripped_lines.append(l)
            lines = stripped_lines
            
        callout_lines = [f'> [!NOTE]- {title}']
        for l in lines:
            if l.strip():
                callout_lines.append(f'> {l}')
            else:
                callout_lines.append('>')
                
        return '\n'.join(callout_lines)

    return re.sub(r'<details>\s*<summary>(.*?)</summary>(.*?)</details>', repl, content, flags=re.DOTALL)

def convert_links_to_wikilinks(content: str) -> str:
    # Convert [Title](./path/file.md) or [Title](file.md) to [[file|Title]]
    def link_repl(match):
        title = match.group(1)
        path = match.group(2)
        if path.startswith(('http://', 'https://', '#', 'mailto:')):
            return match.group(0)
        if path.endswith('.md'):
            basename = os.path.splitext(os.path.basename(path))[0]
            # If title is identical or very similar to basename, use [[basename]]
            if title.lower() == basename.lower().replace('-', ' '):
                return f'[[{basename}]]'
            return f'[[{basename}|{title}]]'
        return match.group(0)

    # Only replace standard markdown links that don't look like image links ![]
    # Pattern: (?<!!)\[(.*?)\]\((.*?\.md(?:\#[^\)]*)?)\)
    pattern = re.compile(r'(?<!\!)\[([^\]]+)\]\(([^)]+\.md)\)')
    return pattern.sub(link_repl, content)

def generate_yaml_frontmatter(file_path: str, content: str) -> tuple[str, bool]:
    # Returns (new_content, was_added)
    if content.strip().startswith('---'):
        return content, False

    rel_path = file_path.replace('\\', '/')
    parts = rel_path.split('/')
    module = parts[0] if parts[0].startswith(('0', '1')) else 'engineering'
    subfolder = parts[1] if len(parts) > 2 else 'overview'
    filename = os.path.splitext(os.path.basename(file_path))[0]
    
    # Extract Title from # Header
    title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if title_match:
        raw_title = title_match.group(1).strip()
        title = clean_emojis(raw_title).replace('"', "'").strip()
    else:
        title = filename.replace('-', ' ').title()
        
    # Difficulty heuristic
    if module in ['01-fundamentals']:
        difficulty = 'Beginner'
    elif module in ['02-concepts', '03-technologies', '04-frontend-engineering']:
        difficulty = 'Intermediate'
    elif module in ['05-backend-engineering', '06-data-engineering', '08-cloud-engineering', '10-system-design']:
        difficulty = 'Advanced'
    elif module in ['13-autonomous-agent-systems']:
        difficulty = 'Principal'
    else:
        difficulty = 'Intermediate'
        
    tag1 = f"module/{module}"
    tag2 = f"{subfolder}/{filename}"
    
    fm_lines = [
        '---',
        f'title: "{title}"',
        'date: 2026-11-16',
        'tags:',
        f'  - {tag1}',
        f'  - {tag2}',
        'aliases:',
        f'  - {filename}',
        f'difficulty: {difficulty}',
        'status: Evergreen',
        f'module: "{module}"',
        '---',
        '',
        content
    ]
    return '\n'.join(fm_lines), True

def clean_headings(content: str) -> str:
    # Clean emojis from lines starting with #
    lines = content.splitlines()
    new_lines = []
    for l in lines:
        if l.startswith('#'):
            new_lines.append(clean_emojis(l))
        else:
            new_lines.append(l)
    return '\n'.join(new_lines)

def process_file(file_path: str) -> dict:
    with open(file_path, 'r', encoding='utf-8') as f:
        original = f.read()

    changed = False
    details_count = len(re.findall(r'<details>', original))
    
    # 1. Clean emojis from headings
    step1 = clean_headings(original)
    if step1 != original:
        changed = True

    # 2. Convert <details> to Obsidian Callout
    step2 = convert_details_to_callout(step1)
    if step2 != step1:
        changed = True

    # 3. Convert markdown file links to Obsidian wikilinks
    step3 = convert_links_to_wikilinks(step2)
    if step3 != step2:
        changed = True

    # 4. Generate Frontmatter if missing
    step4, fm_added = generate_yaml_frontmatter(file_path, step3)
    if fm_added:
        changed = True

    if changed:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(step4)

    return {
        'path': file_path,
        'changed': changed,
        'details_converted': details_count,
        'frontmatter_added': fm_added
    }

def main():
    target_dirs = [
        '01-fundamentals',
        '02-concepts',
        '03-technologies',
        '04-frontend-engineering',
        '05-backend-engineering',
        '06-data-engineering',
        '07-devops-engineering',
        '08-cloud-engineering',
        '09-ai-engineering',
        '10-system-design',
        '11-projects',
        '12-code-templates',
        '13-autonomous-agent-systems',
        '14-daily-learning'
    ]

    total_scanned = 0
    total_changed = 0
    total_details = 0
    total_fm = 0

    print("Starting Obsidian syntax and luxury migration...")
    for mod in target_dirs:
        if not os.path.exists(mod):
            continue
        for root, dirs, files in os.walk(mod):
            dirs[:] = [d for d in dirs if d not in ['.git', '.obsidian', '.system_generated', 'node_modules']]
            for f in files:
                if f.endswith('.md'):
                    p = os.path.join(root, f)
                    total_scanned += 1
                    res = process_file(p)
                    if res['changed']:
                        total_changed += 1
                        total_details += res['details_converted']
                        total_fm += int(res['frontmatter_added'])

    print(f"\nMigration Complete:")
    print(f"Total files scanned: {total_scanned}")
    print(f"Total files modified: {total_changed}")
    print(f"Total <details> blocks converted to callouts: {total_details}")
    print(f"Total YAML frontmatter blocks generated: {total_fm}")

if __name__ == '__main__':
    main()
