#!/usr/bin/env python3
"""
verify_features.py — two-pots 功能验证规范

把 README 里声明的每一项功能都跑一遍，确认输出格式符合预期。
既是质量门禁，也是项目使用者的「功能演示+验收清单」——
跑一下就知道你的环境是不是好的、工具是不是完整的。

用法:
  python3 verify_features.py

退出码: 0 全部通过, 1 有失败项
"""

import json
import subprocess
import sys
import os

TOOL = os.path.join(os.path.dirname(__file__), "two_pots.py")
PASS = 0
FAIL = 0
RESULTS = []


def check(label: str, ok: bool, detail: str = ""):
    global PASS, FAIL
    if ok:
        PASS += 1
        status = "通过"
    else:
        FAIL += 1
        status = "失败"
    RESULTS.append((label, status, detail))
    icon = "✓" if ok else "✗"
    print(f"  {icon} {label}")
    if detail and not ok:
        for line in detail.strip().split("\n"):
            print(f"       {line}")


def run_tool(args: list, timeout: int = 15) -> subprocess.CompletedProcess:
    """Run two_pots.py with given args, return CompletedProcess."""
    return subprocess.run(
        [sys.executable, TOOL] + args,
        capture_output=True, text=True, timeout=timeout
    )


def main():
    global PASS, FAIL
    print("=" * 60)
    print("  two-pots 功能验证规范")
    print("  verify_features.py")
    print("=" * 60)
    print()

    # ----- 1. 基本模式: 两个命令对比 -----
    print("[1/7] 基本对比模式 (Table)")
    r = run_tool(["echo hello", "echo world"])
    check("退出码为 0", r.returncode == 0, f"实际: {r.returncode}")
    check("输出包含表头", "Metric" in r.stdout, f"stdout[:200]: {r.stdout[:200]}")
    check("输出包含对比行", "exit" in r.stdout.lower() or "Exit" in r.stdout)
    check("标准错误为空", r.stderr.strip() == "", r.stderr[:200])
    print()

    # ----- 2. JSON 模式 -----
    print("[2/7] JSON 输出模式")
    r = run_tool(["--json", "echo hello", "echo world"])
    check("退出码为 0", r.returncode == 0, f"实际: {r.returncode}")
    try:
        data = json.loads(r.stdout)
        is_valid_json = True
    except json.JSONDecodeError as e:
        data = None
        is_valid_json = False
    check("输出是合法 JSON", is_valid_json, str(e) if not is_valid_json else "")
    if is_valid_json:
        check("JSON 是数组且长度为 2", isinstance(data, list) and len(data) == 2,
              f"类型: {type(data).__name__}, 长度: {len(data) if isinstance(data, list) else 'N/A'}")
        if isinstance(data, list) and len(data) == 2:
            for key in ("label", "command", "exit_code", "elapsed_sec", "stdout", "stdout_lines"):
                check(f"条目包含字段: {key}", key in data[0], f"字段列表: {list(data[0].keys())}")
    check("标准错误为空", r.stderr.strip() == "", r.stderr[:200])
    print()

    # ----- 3. 命名实验 (--name) -----
    print("[3/7] 命名实验 (--name)")
    r = run_tool(["--name", "测试实验", "echo A", "echo B"])
    check("退出码为 0", r.returncode == 0, f"实际: {r.returncode}")
    check("输出包含实验名称", "测试实验" in r.stdout or "测试" in r.stdout,
          f"stdout[:300]: {r.stdout[:300]}")
    print()

    # ----- 4. HTML 报告 (--html) -----
    print("[4/7] HTML 报告生成 (--html)")
    import tempfile
    tmp_html = os.path.join(tempfile.gettempdir(), "two-pots-test-report.html")
    r = run_tool(["--html", "--output", tmp_html, "echo A", "echo B"])
    check("退出码为 0", r.returncode == 0, f"实际: {r.returncode}")
    check("HTML 文件已创建", os.path.exists(tmp_html), f"路径: {tmp_html}")
    if os.path.exists(tmp_html):
        with open(tmp_html) as f:
            content = f.read()
        check("包含 DOCTYPE 或 html 标签",
              "<!DOCTYPE" in content or "<html" in content,
              f"前 200 字符: {content[:200]}")
        check("包含 Exit code", "Exit code" in content or "exit" in content.lower())
        os.unlink(tmp_html)
    check("标准错误为空", r.stderr.strip() == "", r.stderr[:200])
    print()

    # ----- 5. Diff 模式 (--diff) -----
    print("[5/7] 差异对比模式 (--diff)")
    r = run_tool(["--diff", "echo A", "echo B"])
    check("退出码为 0", r.returncode == 0, f"实际: {r.returncode}")
    check("输出差异内容", bool(r.stdout.strip()), "stdout 为空")
    check("输出包含 diff 标记", "diff" in r.stdout or "---" in r.stdout or "@@" in r.stdout or "A" in r.stdout,
          f"stdout[:200]: {r.stdout[:200]}")
    print()

    # ----- 6. 多轮重复 (--repeat) -----
    print("[6/7] 多轮重复实验 (--repeat)")
    r = run_tool(["--repeat", "3", "--name", "稳定性", "echo hello", "echo world"], timeout=30)
    check("退出码为 0", r.returncode == 0, f"实际: {r.returncode}")
    check("输出包含统计数据",
          any(kw in r.stdout for kw in ("mean", "Mean", "std", "Std", "median", "Median", "P50", "P90")),
          f"stdout[:500]: {r.stdout[:500]}")
    print()

    # ----- 7. --cmd-a / --cmd-b 替代传参 -----
    print("[7/7] 替代参数模式 (--cmd-a / --cmd-b)")
    r = run_tool(["--cmd-a", "echo from A", "--cmd-b", "echo from B"])
    check("退出码为 0", r.returncode == 0, f"实际: {r.returncode}")
    check("输出包含对比表", "Metric" in r.stdout or "Exit" in r.stdout)
    print()

    # ----- 汇总 -----
    print("=" * 60)
    total = PASS + FAIL
    print(f"  结果: {PASS}/{total} 通过, {FAIL} 失败")
    print("=" * 60)
    print()

    if FAIL > 0:
        print("失败项:")
        for label, status, detail in RESULTS:
            if status == "失败":
                print(f"  ✗ {label}: {detail[:120]}")
        print()
        sys.exit(1)
    else:
        print("所有功能验证通过。")
        print()


if __name__ == "__main__":
    main()
