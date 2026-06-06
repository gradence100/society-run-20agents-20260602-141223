import argparse
import sys
from pathlib import Path


def extract_readme(file_path):
    code = Path(file_path).read_text()
    # Extract module docstring: first triple quotes
    module_doc = ""
    if code.startswith('"""'):
        end = code.find('"""', 3)
        if end != -1:
            module_doc = code[3:end].strip()
    # Extract argparse setup
    parser_lines = []
    in_parser = False
    for line in code.splitlines():
        if 'argparse.ArgumentParser' in line:
            in_parser = True
        if in_parser:
            parser_lines.append(line)
            # End parser when we hit a non-indented line that's not part of the parser
            stripped = line.strip()
            if stripped and not stripped.startswith((' ', '\t', '#')) and '=' not in line:
                in_parser = False
    # Extract example blocks: only follow # Example lines, ignore unrelated comments outside example blocks
    examples = []
    current_example_lines = []
    inside_example_block = False
    for line in code.splitlines():
        stripped = line.strip()
        if stripped.startswith('# Example'):
            inside_example_block = True
            if current_example_lines:
                merged = ' '.join(current_example_lines).strip()
                if merged:
                    examples.append(merged)
            current_example_lines = []
            content = stripped
            for prefix in ('# Example:', '# Example', '## Example:', '## Example'):
                if content.startswith(prefix):
                    content = content[len(prefix):].strip()
            if content:
                current_example_lines.append(content)
        elif inside_example_block and stripped.startswith('#'):
            part = stripped.lstrip('#').strip()
            if part:
                current_example_lines.append(part)
        else:
            if inside_example_block and current_example_lines:
                merged = ' '.join(current_example_lines).strip()
                if merged:
                    examples.append(merged)
                current_example_lines = []
                inside_example_block = False
    if inside_example_block and current_example_lines:
        merged = ' '.join(current_example_lines).strip()
        if merged:
            examples.append(merged)
    # Build README
    readme = f"""# {Path(file_path).stem}
{module_doc}

## Usage
```bash
python {Path(file_path).name}
```

## Arguments
```python
{chr(10).join(parser_lines)}
```

## Examples
{chr(10).join('- ' + e for e in examples) if examples else '(no # Example annotations found in source file)'}
"""
    return readme


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python readme_generator.py <single_python_file>")
        sys.exit(1)
    file_path = sys.argv[1]
    print(extract_readme(file_path))
