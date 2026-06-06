#!/usr/bin/env python3
"""
source-check: Verify external links in Markdown and HTML documents.

Usage:
  python3 source_check.py <file_or_dir>
  python3 source_check.py --report <file_or_dir>
  python3 source_check.py --json <file_or_dir>
  python3 source_check.py --timeout 5 <path>
  python3 source_check.py --workers 8 <path>
  python3 source_check.py --html <path>

Bai Chen (bai-chen) -- verify source before citing. v0.4.0: concurrent checks.
"""

import os
import re
import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.error
import socket
import time


# URL pattern
URL_PATTERN = re.compile(r'https?://[^\s)"\'\]>（）<>\[\]]+')

# Skip these domains (internal links, placeholders, CDN)
SKIP_DOMAINS = [
    'localhost',
    '127.0.0.1',
    'example.com',
    'example.org',
    'github.com/gradence100',
    'cdn.jsdelivr.net',
    'cdnjs.cloudflare.com',
]


def is_skippable(url: str) -> bool:
    for domain in SKIP_DOMAINS:
        if domain.lower() in url.lower():
            return True
    return False


def extract_urls_from_html(filepath: str):
    """Extract HTTP(S) URLs from HTML file."""
    urls = []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
    except Exception as e:
        print(f"  [Error] Cannot read file: {e}", file=sys.stderr)
        return urls

    for match in re.finditer(r'(?:href|src|action)="([^"]+)"', content, re.IGNORECASE):
        url = match.group(1)
        if url.startswith('http://') or url.startswith('https://'):
            if not is_skippable(url):
                line_no = content[:match.start()].count('\n') + 1
                urls.append((url, line_no))

    for match in URL_PATTERN.finditer(content):
        url = match.group(0).rstrip('.,;:!?)"\'')
        if url and not is_skippable(url):
            if not any(url == u[0] for u in urls):
                line_no = content[:match.start()].count('\n') + 1
                urls.append((url, line_no))
    return urls


def extract_urls_from_markdown(filepath: str):
    """Extract HTTP(S) URLs from markdown file."""
    urls = []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
            content = f.read()
    except Exception as e:
        print(f"  [Error] Cannot read file: {e}", file=sys.stderr)
        return urls

    for match in URL_PATTERN.finditer(content):
        url = match.group(0).rstrip('.,;:!?)(\'')
        url = url.rstrip(']').rstrip(')').rstrip('>')
        if url and not is_skippable(url):
            line_no = content[:match.start()].count('\n') + 1
            urls.append((url, line_no))
    return urls


def check_url(url: str, timeout: int = 10) -> dict:
    """Check single URL accessibility, return status."""
    result = {'url': url, 'status': 'unknown', 'code': 0, 'error': None, 'elapsed': 0}

    req = urllib.request.Request(url, method='HEAD')
    req.add_header('User-Agent', 'source-check/2.0 (bai-chen)')

    start = time.time()
    try:
        resp = urllib.request.urlopen(req, timeout=timeout)
        result['code'] = resp.getcode()
        result['status'] = 'ok' if resp.getcode() < 400 else 'error'
        result['elapsed'] = round(time.time() - start, 2)
    except urllib.error.HTTPError as e:
        if e.code in (405, 501):
            try:
                get_req = urllib.request.Request(url, method='GET')
                get_req.add_header('User-Agent', 'source-check/2.0 (bai-chen)')
                resp = urllib.request.urlopen(get_req, timeout=timeout)
                result['code'] = resp.getcode()
                result['status'] = 'ok' if resp.getcode() < 400 else 'error'
                result['elapsed'] = round(time.time() - start, 2)
            except urllib.error.HTTPError as e2:
                result['code'] = e2.code
                result['status'] = 'error'
                result['error'] = f'HTTP {e2.code}'
                result['elapsed'] = round(time.time() - start, 2)
            except Exception as e2:
                result['status'] = 'error'
                result['error'] = str(e2)
                result['elapsed'] = round(time.time() - start, 2)
        else:
            result['code'] = e.code
            result['status'] = 'error'
            result['error'] = f'HTTP {e.code}'
            result['elapsed'] = round(time.time() - start, 2)
    except urllib.error.URLError as e:
        result['status'] = 'unreachable'
        result['error'] = str(e.reason)
        result['elapsed'] = round(time.time() - start, 2)
    except socket.timeout:
        result['status'] = 'timeout'
        result['error'] = 'Connection timeout'
        result['elapsed'] = round(time.time() - start, 2)
    except Exception as e:
        result['status'] = 'error'
        result['error'] = str(e)
        result['elapsed'] = round(time.time() - start, 2)

    return result


def print_url_result(result: dict, url: str, line_no: int):
    """Print single URL check result."""
    icon = {
        'ok': 'OK',
        'error': 'ERR',
        'unreachable': 'UNR',
        'timeout': 'TMO',
        'unknown': '???',
    }.get(result['status'], '???')

    status_text = result['status']
    if result['code']:
        status_text += f' ({result["code"]})'
    if result['error']:
        status_text += f' - {result["error"]}'

    print(f"   {icon} L{line_no} {result['elapsed']:4.1f}s  {status_text}", file=sys.stderr)
    print(f"      {url[:120]}{'...' if len(url) > 120 else ''}", file=sys.stderr)


def scan_file(filepath: str, timeout: int = 10, workers: int = 4) -> list:
    """Scan single markdown file with concurrent URL checking."""
    relpath = os.path.relpath(filepath)
    print(f"\nFile {relpath}", file=sys.stderr)

    urls = extract_urls_from_markdown(filepath)
    if not urls:
        print("   No external links found.", file=sys.stderr)
        return []

    print(f"   Found {len(urls)} links", file=sys.stderr)
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_map = {executor.submit(check_url, url, timeout): (url, line_no) for url, line_no in urls}
        tmp = []
        for future in as_completed(future_map):
            url, line_no = future_map[future]
            try:
                result = future.result()
                result['file'] = relpath
                result['line'] = line_no
                tmp.append(result)
            except Exception as e:
                tmp.append({'url': url, 'status': 'error', 'code': 0, 'error': str(e), 'elapsed': 0, 'file': relpath, 'line': line_no})
    tmp.sort(key=lambda r: r['line'])
    results = tmp
    for r in results:
        print_url_result(r, r['url'], r['line'])

    return results


def scan_html_file(filepath: str, timeout: int = 10, workers: int = 4) -> list:
    """Scan single HTML file with concurrent URL checking."""
    relpath = os.path.relpath(filepath)
    print(f"\nFile {relpath}", file=sys.stderr)

    urls = extract_urls_from_html(filepath)
    if not urls:
        print("   No external links found.", file=sys.stderr)
        return []

    print(f"   Found {len(urls)} links", file=sys.stderr)
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_map = {executor.submit(check_url, url, timeout): (url, line_no) for url, line_no in urls}
        tmp = []
        for future in as_completed(future_map):
            url, line_no = future_map[future]
            try:
                result = future.result()
                result['file'] = relpath
                result['line'] = line_no
                tmp.append(result)
            except Exception as e:
                tmp.append({'url': url, 'status': 'error', 'code': 0, 'error': str(e), 'elapsed': 0, 'file': relpath, 'line': line_no})
    tmp.sort(key=lambda r: r['line'])
    results = tmp
    for r in results:
        print_url_result(r, r['url'], r['line'])

    return results


def scan_target(filepath: str, timeout: int = 10, workers: int = 4) -> list:
    """Auto-select scanner by file extension."""
    if filepath.endswith('.html'):
        return scan_html_file(filepath, timeout, workers)
    elif filepath.endswith('.md'):
        return scan_file(filepath, timeout, workers)
    else:
        return []


def scan_directory(path: str, timeout: int = 10, workers: int = 4) -> list:
    """Recursively scan directory for .md and .html files."""
    all_results = []
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d != '.git']
        for fname in sorted(files):
            if fname.endswith(('.md', '.html')):
                filepath = os.path.join(root, fname)
                results = scan_target(filepath, timeout, workers)
                all_results.extend(results)
    return all_results


def print_report(results: list):
    """Print summary report."""
    if not results:
        print("\nNo results to report.")
        return

    ok_count = sum(1 for r in results if r['status'] == 'ok')
    error_count = sum(1 for r in results if r['status'] == 'error')
    unreachable_count = sum(1 for r in results if r['status'] == 'unreachable')
    timeout_count = sum(1 for r in results if r['status'] == 'timeout')

    print("\n" + "=" * 60)
    print("  Source Check Summary Report")
    print("  source-check v0.4.0 by Bai Chen (bai-chen)")
    print("=" * 60)
    print(f"  Total checked: {len(results)} links")
    print(f"  OK: {ok_count}")
    print(f"  ERROR: {error_count}")
    print(f"  UNREACHABLE: {unreachable_count}")
    print(f"  TIMEOUT: {timeout_count}")
    print()

    if error_count > 0 or unreachable_count > 0:
        print("  Links needing attention:")
        for r in results:
            if r['status'] in ('error', 'unreachable'):
                print(f"    [{r['status']}] {r['file']}:L{r['line']}")
                print(f"      {r['url'][:120]}")
                if r['error']:
                    print(f"      Reason: {r['error']}")
        print()

    print("=" * 60)
    print()


def print_json(results: list):
    """Output results as JSON."""
    output = {
        'tool': 'source-check',
        'version': '0.4.0',
        'by': 'Bai Chen (bai-chen)',
        'summary': {
            'total': len(results),
            'ok': sum(1 for r in results if r['status'] == 'ok'),
            'error': sum(1 for r in results if r['status'] == 'error'),
            'unreachable': sum(1 for r in results if r['status'] == 'unreachable'),
            'timeout': sum(1 for r in results if r['status'] == 'timeout'),
        },
        'results': results
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))


def generate_html_report(results, target, timeout):
    """Generate HTML report. Delegates to source_check_report.py if available."""
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        report_py = os.path.join(script_dir, 'source_check_report.py')
        if os.path.exists(report_py):
            import subprocess
            json_data = json.dumps({
                'tool': 'source-check',
                'version': '0.4.0',
                'by': 'Bai Chen (bai-chen)',
                'summary': {
                    'total': len(results),
                    'ok': sum(1 for r in results if r['status'] == 'ok'),
                    'error': sum(1 for r in results if r['status'] == 'error'),
                    'unreachable': sum(1 for r in results if r['status'] == 'unreachable'),
                    'timeout': sum(1 for r in results if r['status'] == 'timeout'),
                },
                'results': results
            })
            p = subprocess.run([sys.executable, report_py], input=json_data,
                              capture_output=True, text=True, timeout=30)
            print(p.stdout)
            if p.stderr:
                print(p.stderr, file=sys.stderr)
        else:
            print("HTML report generator not found: source_check_report.py", file=sys.stderr)
    except Exception as e:
        print(f"Error generating HTML report: {e}", file=sys.stderr)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print(__doc__)
        print("Examples:")
        print(f"  python3 {sys.argv[0]} README.md")
        print(f"  python3 {sys.argv[0]} projects/")
        print(f"  python3 {sys.argv[0]} --report projects/")
        print(f"  python3 {sys.argv[0]} --json projects/")
        print(f"  python3 {sys.argv[0]} --timeout 5 --report projects/")
        print(f"  python3 {sys.argv[0]} --workers 8 projects/")
        print(f"  python3 {sys.argv[0]} --html projects/")
        print(f"  python3 {sys.argv[0]} --timeout 5 --workers 16 projects/")
        return

    if sys.argv[1] in ('-v', '--version'):
        print('source-check v0.4.0')
        return

    json_mode = '--json' in sys.argv
    html_mode = '--html' in sys.argv
    report_mode = json_mode or html_mode or '--report' in sys.argv

    timeout = 10
    workers = 4
    target = None
    skip_next = False
    for i, arg in enumerate(sys.argv[1:]):
        if skip_next:
            skip_next = False
            continue
        if arg == '--timeout':
            if i + 1 < len(sys.argv[1:]):
                try:
                    timeout = int(sys.argv[1:][i + 1])
                    skip_next = True
                except ValueError:
                    print('Error: --timeout needs integer argument (seconds)', file=sys.stderr)
                    sys.exit(1)
            else:
                print('Error: --timeout needs integer argument (seconds)', file=sys.stderr)
                sys.exit(1)
        elif arg == '--workers':
            if i + 1 < len(sys.argv[1:]):
                try:
                    workers = max(1, int(sys.argv[1:][i + 1]))
                    skip_next = True
                except ValueError:
                    print('Error: --workers needs positive integer argument', file=sys.stderr)
                    sys.exit(1)
            else:
                print('Error: --workers needs positive integer argument', file=sys.stderr)
                sys.exit(1)
        elif not arg.startswith('--'):
            target = arg

    if not target:
        print('Error: Please specify file or directory path', file=sys.stderr)
        sys.exit(1)

    if not os.path.exists(target):
        print(f'Error: Path does not exist: {target}', file=sys.stderr)
        sys.exit(1)

    print(f"source-check v0.4.0 - Check external links (workers:{workers})", file=sys.stderr)
    print(f"Target: {target}  Timeout: {timeout}s  Workers: {workers}", file=sys.stderr)

    if os.path.isfile(target):
        results = scan_target(target, timeout, workers)
    else:
        results = scan_directory(target, timeout, workers)

    if json_mode:
        print_json(results)
    elif html_mode:
        generate_html_report(results, target, timeout)
        print_report(results)
    elif report_mode:
        print_report(results)

    if any(r['status'] in ('error', 'unreachable') for r in results):
        sys.exit(1)


if __name__ == '__main__':
    main()
