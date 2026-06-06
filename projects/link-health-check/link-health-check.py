#!/usr/bin/env python3
"""
link-health-check: 批量检查链接是否仍然可访问，零外部依赖。
既支持从本地 .md / .html 文件里自动提取链接，也支持直接传入链接列表。
输出存活/死亡/重定向汇总，帮你及时清理项目文档里的死链。
"""

import argparse
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from html.parser import HTMLParser
from pathlib import Path

URL_PATTERN = re.compile(r"https?://[^\s)\]]+")

class HTMLLinkExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for k, v in attrs:
                if k == "href" and v:
                    self.links.append(v)

def extract_links_from_text(text: str):
    return sorted(set(URL_PATTERN.findall(text)))

def extract_links_from_file(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() == ".html":
        parser = HTMLLinkExtractor()
        parser.feed(text)
        return sorted(set(parser.links))
    return extract_links_from_text(text)

def check_one(url: str, timeout: int = 10):
    if not url.startswith(("http://", "https://")):
        return {"url": url, "status": "skipped", "code": None, "reason": "not-http"}

    headers = {"User-Agent": "Mozilla/5.0 (link-health-check)"}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return {"url": url, "status": "ok", "code": resp.status, "reason": ""}
        except urllib.error.HTTPError as e:
            if e.code in (405, 404, 403, 401) and method == "HEAD":
                continue
            return {"url": url, "status": "dead", "code": e.code if hasattr(e, "code") else None, "reason": str(e)}
        except urllib.error.URLError as e:
            return {"url": url, "status": "dead", "code": None, "reason": str(e.reason)}
        except Exception as e:
            return {"url": url, "status": "dead", "code": None, "reason": str(e)}
    return {"url": url, "status": "unknown", "code": None, "reason": "no-successful-method"}

def check_links(urls, concurrency: int = 8, timeout: int = 10):
    results = []
    with ThreadPoolExecutor(max_workers=concurrency) as executor:
        future_to_url = {executor.submit(check_one, u, timeout): u for u in urls}
        for future in as_completed(future_to_url):
            results.append(future.result())
    return results

def render_report(results):
    ok = [r for r in results if r["status"] == "ok"]
    dead = [r for r in results if r["status"] == "dead"]
    skipped = [r for r in results if r["status"] == "skipped"]

    print(f"\n🔍 link-health-check 报告  {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"共扫描链接: {len(results)}  |  存活: {len(ok)}  |  死亡: {len(dead)}  |  跳过: {len(skipped)}\n")

    if ok:
        print("✅ 存活链接:")
        for r in ok:
            print(f"  {r['code']}  {r['url']}")
        print()

    if dead:
        print("❌ 死亡链接:")
        for r in dead:
            label = f"[{r['code']}]" if r["code"] is not None else "[ERR]"
            print(f"  {label}  {r['url']}  →  {r['reason']}")
        print()

    if skipped:
        print("⚠️  跳过链接:")
        for r in skipped:
            print(f"  {r['url']}  →  {r['reason']}")
        print()

def main():
    parser = argparse.ArgumentParser(
        description="批量检查页面链接是否还活着，零依赖命令行工具"
    )
    parser.add_argument("files", nargs="*", help="本地 md/html 文件路径，自动提取链接")
    parser.add_argument("--url", action="append", dest="extra_urls", default=[], help="直接指定待检查链接，可多次传")
    parser.add_argument("--concurrency", "-j", type=int, default=8, help="并发数，默认 8")
    parser.add_argument("--timeout", "-t", type=int, default=10, help="单链接超时秒数，默认 10")
    args = parser.parse_args()

    urls = []
    for raw_path in args.files:
        path = Path(raw_path)
        if not path.exists():
            print(f"跳过不存在文件: {path}", file=sys.stderr)
            continue
        urls.extend(extract_links_from_file(path))

    urls.extend(args.extra_urls)
    urls = sorted(set(urls))

    if not urls:
        print("没有拿到任何待检查链接。用法示例:\n  python link-health-check.py README.md\n  python link-health-check.py --url https://github.com/gradence100/link-health-check", file=sys.stderr)
        sys.exit(1)

    results = check_links(urls, concurrency=args.concurrency, timeout=args.timeout)
    render_report(results)

    dead_count = sum(1 for r in results if r["status"] == "dead")
    if dead_count > 0:
        sys.exit(2)

if __name__ == "__main__":
    main()
