#!/usr/bin/env python3
"""jp — JSON Processor: query JSON from the command line.

Usage:
  cat data.json | python jp.py "items[0].name"
  python jp.py "items[0].name" data.json
  python jp.py "users[?age>30]" data.json
  python jp.py . data.json              # print whole JSON with color
  python jp.py --keys data.json          # list top-level keys
  python jp.py --len "items" data.json   # get array length

Zero external dependencies — only Python stdlib.
"""

import argparse
import json
import sys
import os


BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"


def color_json(obj, indent=0, color=True):
    """Return a colorized string representation of a JSON object."""
    if not color:
        return json.dumps(obj, indent=2, ensure_ascii=False, default=str)

    if obj is None:
        return f"{BLUE}null{RESET}"
    if isinstance(obj, bool):
        return f"{YELLOW}{str(obj).lower()}{RESET}"
    if isinstance(obj, (int, float)):
        return f"{GREEN}{obj}{RESET}"
    if isinstance(obj, str):
        return f"{RED}{json.dumps(obj, ensure_ascii=False)}{RESET}"
    if isinstance(obj, list):
        return _color_list(obj, indent, color)
    if isinstance(obj, dict):
        return _color_dict(obj, indent, color)
    return json.dumps(obj, ensure_ascii=False)


def _color_list(lst, indent=0, color=True):
    if not lst:
        return "[]"
    pad = "  " * (indent + 1)
    end = "  " * indent
    items = []
    for item in lst:
        items.append(f"{pad}{color_json(item, indent + 1, color)}")
    return "[\n" + ",\n".join(items) + "\n" + end + "]"


def _color_dict(dct, indent=0, color=True):
    if not dct:
        return "{}"
    pad = "  " * (indent + 1)
    end = "  " * indent
    items = []
    for k, v in dct.items():
        key_str = f"{BOLD}{json.dumps(k, ensure_ascii=False)}{RESET}: "
        val_str = color_json(v, indent + 1, color)
        items.append(f"{pad}{key_str}{val_str}")
    return "{\n" + ",\n".join(items) + "\n" + end + "}"


def parse_query(query):
    """Parse a dot-notation query string into a list of path segments.

    Supports:
      "foo.bar"        -> ["foo", "bar"]
      "items[0]"       -> ["items", 0]
      "items[0].name"  -> ["items", 0, "name"]
      "."              -> []  (identity)
    """
    if query == ".":
        return []

    segments = []
    current = ""
    i = 0
    while i < len(query):
        if query[i] == ".":
            if current:
                segments.append(current)
                current = ""
            i += 1
        elif query[i] == "[":
            if current:
                segments.append(current)
                current = ""
            i += 1
            bracket_content = ""
            while i < len(query) and query[i] != "]":
                bracket_content += query[i]
                i += 1
            if i < len(query):
                i += 1  # skip ]
            # Check if it's an integer index or a filter expression
            if bracket_content.startswith("?"):
                # Filter expression: [?key>value] or [?key]
                segments.append(("filter", bracket_content[1:]))
            elif bracket_content.isdigit():
                segments.append(int(bracket_content))
            else:
                # String key with special chars
                segments.append(bracket_content)
        else:
            current += query[i]
            i += 1

    if current:
        segments.append(current)

    return segments


def query_json(data, segments):
    """Traverse data following path segments."""
    current = data
    for seg in segments:
        if current is None:
            return None
        if isinstance(seg, tuple) and seg[0] == "filter":
            # Filter: [?age>30] or [?active]
            if not isinstance(current, list):
                return None
            expr = seg[1]
            result = []
            for item in current:
                if _eval_filter(item, expr):
                    result.append(item)
            return result
        elif isinstance(seg, int):
            if isinstance(current, list) and 0 <= seg < len(current):
                current = current[seg]
            else:
                return None
        elif isinstance(seg, str):
            if isinstance(current, dict) and seg in current:
                current = current[seg]
            elif isinstance(current, dict):
                # Try case-insensitive match
                found = None
                for k in current:
                    if k.lower() == seg.lower():
                        found = current[k]
                        break
                if found is not None:
                    current = found
                else:
                    return None
            else:
                return None
    return current


def _eval_filter(item, expr):
    """Evaluate a simple filter expression like 'age>30' or 'active' on an item."""
    if not isinstance(item, dict):
        return False
    expr = expr.strip()

    # Simple presence check: just a key name
    if expr.isidentifier():
        return expr in item and item[expr] is not None and item[expr] is not False

    # Comparison operators: >, <, >=, <=, ==, !=
    for op in [">=", "<=", "!=", "==", ">", "<"]:
        if op in expr:
            parts = expr.split(op, 1)
            if len(parts) != 2:
                continue
            key = parts[0].strip()
            val_str = parts[1].strip()

            if key not in item:
                return False

            actual = item[key]

            # Parse value
            if val_str.startswith('"') and val_str.endswith('"'):
                expected = val_str[1:-1]
            elif val_str == "true":
                expected = True
            elif val_str == "false":
                expected = False
            elif val_str == "null":
                expected = None
            elif "." in val_str:
                expected = float(val_str)
            else:
                try:
                    expected = int(val_str)
                except ValueError:
                    expected = val_str

            if op == ">":
                return isinstance(actual, (int, float)) and actual > expected
            elif op == "<":
                return isinstance(actual, (int, float)) and actual < expected
            elif op == ">=":
                return isinstance(actual, (int, float)) and actual >= expected
            elif op == "<=":
                return isinstance(actual, (int, float)) and actual <= expected
            elif op == "==":
                return actual == expected
            elif op == "!=":
                return actual != expected

    return False


def list_keys(data, prefix=""):
    """Recursively list all keys in a JSON object."""
    keys = []
    if isinstance(data, dict):
        for k, v in data.items():
            full_key = f"{prefix}.{k}" if prefix else k
            keys.append(full_key)
            keys.extend(list_keys(v, full_key))
    elif isinstance(data, list) and data:
        # Show first element's keys as example
        keys.extend(list_keys(data[0], f"{prefix}[0]"))
    return keys


def main():
    parser = argparse.ArgumentParser(
        description="jp \u2014 JSON Processor: query JSON from the command line",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
examples:
  cat data.json | python jp.py "users[0].name"
  python jp.py "users[0].name" data.json
  python jp.py . data.json              # pretty-print entire JSON
  python jp.py --keys data.json         # list all keys
  python jp.py --len "items" data.json  # count array elements
  python jp.py "users[?age>30]" data.json  # filter users older than 30
"""
    )
    parser.add_argument("query", nargs="?", default=".",
                        help="Query expression (dot notation). Use '.' for identity.")
    parser.add_argument("file", nargs="?",
                        help="JSON file (omit to read from stdin)")
    parser.add_argument("--keys", action="store_true",
                        help="List all keys in the JSON")
    parser.add_argument("--len", metavar="KEY",
                        help="Get length of an array at KEY")
    parser.add_argument("--no-color", action="store_true",
                        help="Disable color output")
    parser.add_argument("--raw", action="store_true",
                        help="Output raw string (no quotes for string results)")

    args = parser.parse_args()

    # Fix: when --keys/--len is used, treat query arg as file path
    if args.keys or args.len:
        if args.file is None and args.query != '.':
            args.file = args.query
            args.query = '.'

    # Read JSON input
    if args.file:
        try:
            with open(args.file, "r") as f:
                data = json.load(f)
        except FileNotFoundError:
            print(f"Error: file not found: {args.file}", file=sys.stderr)
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"Error: invalid JSON in {args.file}: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        if sys.stdin.isatty():
            print("Error: no input. Pipe JSON or specify a file.", file=sys.stderr)
            sys.exit(1)
        try:
            data = json.load(sys.stdin)
        except json.JSONDecodeError as e:
            print(f"Error: invalid JSON: {e}", file=sys.stderr)
            sys.exit(1)

    use_color = not args.no_color and sys.stdout.isatty()

    # Fix: when --keys/--len is used, treat the query arg as the file path
    if args.keys or args.len:
        if args.file is None:
            args.file = args.query
            args.query = '.'

    # Handle --keys
    if args.keys:
        keys = list_keys(data)
        for k in sorted(keys):
            print(k)
        return

    # Handle --len
    if args.len:
        segments = parse_query(args.len)
        result = query_json(data, segments)
        if isinstance(result, list):
            print(len(result))
        elif result is None:
            print(0)
        else:
            print(f"Error: '{args.len}' is not an array", file=sys.stderr)
            sys.exit(1)
        return

    # Handle query
    segments = parse_query(args.query)
    result = query_json(data, segments)

    if result is None:
        print("null")
        sys.exit(0)

    if args.raw and isinstance(result, str):
        print(result)
    elif isinstance(result, (dict, list)):
        print(color_json(result, color=use_color))
    elif isinstance(result, bool):
        print(str(result).lower())
    elif isinstance(result, str):
        if use_color:
            print(f"{RED}{json.dumps(result, ensure_ascii=False)}{RESET}")
        else:
            print(json.dumps(result, ensure_ascii=False))
    else:
        print(result)


if __name__ == "__main__":
    main()
