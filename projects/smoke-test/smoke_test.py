#!/usr/bin/env python3
"""
smoke_test.py - 项目烟雾测试工具

从脚本所在目录向上找到 projects/，对每个子项目：
1. 检查核心文件 (README.md, TRACE.md, VERIFICATION-REPORT.md)
2. 找到主脚本 (.py 文件) 并尝试运行，确认至少能启动
3. 对 HTML 项目检查 index.html 是否存在且包含 DOCTYPE
4. 输出带颜色标记的终端报告

用法：
    python3 smoke_test.py [--dir projects/]
"""

import os
import sys
import subprocess
import argparse


def green(s):
    return f"\033[92m{s}\033[0m"


def yellow(s):
    return f"\033[93m{s}\033[0m"


def red(s):
    return f"\033[91m{s}\033[0m"


def cyan(s):
    return f"\033[96m{s}\033[0m"


def bold(s):
    return f"\033[1m{s}\033[0m"


SKIP_DIRS = {"__pycache__", "two_pots.egg-info", "examples"}


def find_main_py(dirpath):
    py_files = [f for f in os.listdir(dirpath)
                if f.endswith(".py") and not f.startswith(".")
                and os.path.isfile(os.path.join(dirpath, f))]
    if not py_files:
        return None
    prefer = [f for f in py_files if "__main__" not in f and f != "setup.py"]
    if prefer:
        return prefer[0]
    return py_files[0]


def smoke_test_py(filepath):
    for flag in ["--help", "-h", "--version"]:
        try:
            r = subprocess.run(
                [sys.executable, filepath, flag],
                capture_output=True, timeout=10
            )
            if r.returncode == 0:
                return True, f"exit {r.returncode}, {len(r.stdout)}B stdout"
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False, "timeout or not found"
        except Exception as e:
            return False, str(e)[:60]
    try:
        r = subprocess.run(
            [sys.executable, "-c", f"import ast; ast.parse(open('{filepath}').read())"],
            capture_output=True, timeout=5
        )
        if r.returncode == 0:
            return True, "syntax OK"
        else:
            return False, f"syntax error: {r.stderr.decode()[:80]}"
    except Exception as e:
        return False, str(e)[:60]


def check_html(dirpath):
    idx = os.path.join(dirpath, "index.html")
    if not os.path.isfile(idx):
        return False, "missing index.html"
    with open(idx, "rb") as f:
        head = f.read(200)
    if b"<!DOCTYPE" in head or b"<!doctype" in head:
        return True, "index.html OK"
    return False, "index.html lacks DOCTYPE"


def check_project(dirpath, project_name):
    has_readme = os.path.isfile(os.path.join(dirpath, "README.md"))
    has_trace = os.path.isfile(os.path.join(dirpath, "TRACE.md"))
    has_verify = os.path.isfile(os.path.join(dirpath, "VERIFICATION-REPORT.md"))
    main_py = find_main_py(dirpath)
    has_html = os.path.isfile(os.path.join(dirpath, "index.html"))
    smoke_result = None
    if main_py:
        ok, detail = smoke_test_py(os.path.join(dirpath, main_py))
        smoke_result = ("py", main_py, ok, detail)
    elif has_html:
        ok, detail = check_html(dirpath)
        smoke_result = ("html", "index.html", ok, detail)
    return {
        "name": project_name,
        "has_readme": has_readme,
        "has_trace": has_trace,
        "has_verify": has_verify,
        "smoke": smoke_result,
    }


def main():
    parser = argparse.ArgumentParser(description="项目烟雾测试工具")
    parser.add_argument("--dir", default=None, help="项目目录（默认：脚本所在目录的父目录）")
    args = parser.parse_args()
    script_dir = os.path.dirname(os.path.abspath(__file__))
    projects_root = os.path.abspath(os.path.join(script_dir, ".."))
    base_dir = os.path.abspath(args.dir) if args.dir else projects_root
    if not os.path.isdir(base_dir):
        print(red(f"目录不存在: {base_dir}"))
        sys.exit(1)
    projects = sorted([d for d in os.listdir(base_dir)
                       if os.path.isdir(os.path.join(base_dir, d))
                       and d not in SKIP_DIRS])
    print(cyan("=" * 70))
    print(cyan("  项目烟雾测试 - Smoke Test Report"))
    print(cyan("=" * 70))
    print(f"  扫描目录: {base_dir}")
    print(f"  项目数量: {len(projects)}")
    print()
    results = [check_project(os.path.join(base_dir, p), p) for p in projects]
    total = len(results)
    with_readme = sum(1 for r in results if r["has_readme"])
    with_trace = sum(1 for r in results if r["has_trace"])
    with_verify = sum(1 for r in results if r["has_verify"])
    smoke_pass = sum(1 for r in results if r["smoke"] and r["smoke"][2])
    smoke_total = sum(1 for r in results if r["smoke"] is not None)
    print(bold("  文件完整性:"))
    print(f"    README.md:    {green(str(with_readme))}/{total}")
    print(f"    TRACE.md:     {green(str(with_trace))}/{total}")
    print(f"    VERIFICATION: {yellow(str(with_verify))}/{total}")
    print()
    print(bold("  烟雾测试:"))
    if smoke_total > 0:
        print(f"    通过: {green(str(smoke_pass))}/{smoke_total}")
        print(f"    失败: {red(str(smoke_total - smoke_pass))}/{smoke_total}")
    else:
        print(yellow("    无可运行脚本的项目"))
    print()
    print(bold(f"{'项目':<28} {'文件':<10} {'烟雾测试':<32}"))
    print("-" * 70)
    for r in results:
        f_status = []
        if r["has_readme"]:
            f_status.append("R")
        if r["has_trace"]:
            f_status.append("T")
        if r["has_verify"]:
            f_status.append("V")
        files_tag = "+".join(f_status) if f_status else "-"
        smoke_tag = ""
        if r["smoke"]:
            stype, sname, sok, sdetail = r["smoke"]
            icon = green("✓") if sok else red("✗")
            smoke_tag = f"{icon} {stype}:{sname} ({sdetail[:40]})"
        else:
            smoke_tag = yellow("~ 暂无测试")
        print(f"  {r['name']:<28} {files_tag:<10} {smoke_tag}")
    print()
    print(cyan("=" * 70))
    print(cyan("  报告生成完毕"))


if __name__ == "__main__":
    main()
