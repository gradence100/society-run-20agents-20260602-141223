#!/usr/bin/env python3
"""cmt - commit message assist. 一个文件，帮你写清楚每次提交说了什么。"""
import argparse, os, re, sys, textwrap

TYPES = [
    ("feat", "新功能 — 对使用者来说可见的新能力"),
    ("fix", "修复 — 修了一个使用者会遇到的 bug"),
    ("docs", "文档 — 只改文档不改代码"),
    ("refactor", "重构 — 改内部结构不改外部行为"),
    ("test", "测试 — 加测试或修测试"),
    ("chore", "杂务 — 构建/CI/依赖等不影响生产代码的变动"),
]


def print_guide():
    print(textwrap.dedent("""\
    ── 写好 commit message 的要点 ──

    1. 第一行不超过 72 字，读完就知道这 commit 做什么
    2. 用祈使句：「修复登录态失效」而不是「修复了登录态」
    3. scope 标明影响模块：api、ui、db、config……
    4. 如果必要，空一行后写正文解释为什么这么改
    5. 最后用 Footer 标注 Breaking changes 或关联 Issue

    示例：
      feat(api): 新增按标签筛选文章接口

      后端新增 GET /api/articles?tag=<tag> 接口，
      支持多标签逗号分隔。前端无需调整现有逻辑。

      Closes #42
    """).strip())


def check_message(msg):
    """检查 commit message 质量，返回问题列表。"""
    issues = []
    lines = msg.strip().splitlines()
    if not lines:
        return ["commit message 不能为空"]
    first = lines[0]
    if len(first) > 72:
        issues.append(f"第一行 {len(first)} 字，建议不超过 72 字")
    if first.endswith("."):
        issues.append("第一行末尾不要句号，用祈使句")
    if not re.match(r"^[a-z]+\([^)]*\)?\: ", first):
        issues.append(f"第一行建议按格式: <type>(<scope>): <描述>")
    else:
        m = re.match(r"^([a-z]+)", first)
        if m and m.group(1) not in [t[0] for t in TYPES]:
            types_str = ", ".join(t[0] for t in TYPES)
            issues.append(f"type '{m.group(1)}' 不在推荐列表中 ({types_str})")
    return issues


def format_message(msg_type, scope, summary, body, footer):
    """组装格式化的 commit message。"""
    scope_part = f"({scope})" if scope else ""
    lines = [f"{msg_type}{scope_part}: {summary}"]
    if body:
        lines.append("")
        lines.append(body)
    if footer:
        if not body:
            lines.append("")
        lines.append(footer)
    return "\n".join(lines)


def interactive_mode():
    """交互式引导模式。"""
    print()
    print("=" * 48)
    print("  写一条清楚的 commit message")
    print("=" * 48)
    print_guide()
    print()

    print("选择 type（这次变动的类别）：")
    for i, (t, desc) in enumerate(TYPES, 1):
        print(f"  {i}. {t} — {desc}")
    while True:
        choice = input(f"输入编号 (1-{len(TYPES)}) [1]: ").strip()
        if not choice:
            msg_type = "feat"
            break
        if choice.isdigit() and 1 <= int(choice) <= len(TYPES):
            msg_type = TYPES[int(choice) - 1][0]
            break
        print("  编号无效")

    scope = input("scope（影响模块，可选，如 api/ui/db）: ").strip()

    while True:
        summary = input("简短描述（50 字内说明做了什么）: ").strip()
        if summary:
            break
        print("  描述不能为空")

    print("正文（可选，说明为什么这么改，空行结束）:")
    body_lines = []
    while True:
        line = input("  ")
        if not line:
            break
        body_lines.append(line)
    body = "\n".join(body_lines) if body_lines else ""

    footer = input("Footer（可选，如 Closes #42, BREAKING CHANGE）: ").strip()

    msg = format_message(msg_type, scope, summary, body, footer)
    print()
    print("─" * 48)
    print("生成的 commit message：")
    print("─" * 48)
    print(msg)
    print("─" * 48)

    issues = check_message(msg)
    if issues:
        print()
        print("检查提醒：")
        for issue in issues:
            print(f"  * {issue}")
    else:
        print()
        print("格式检查通过")

    if "--out" in sys.argv:
        idx = sys.argv.index("--out")
        if idx + 1 < len(sys.argv):
            out_path = sys.argv[idx + 1]
            with open(out_path, "w") as f:
                f.write(msg + "\n")
            print(f"已写入 {out_path}")
    elif os.environ.get("CMT_HOOK"):
        with open(os.environ["CMT_HOOK"], "w") as f:
            f.write(msg + "\n")
        print(f"已写入 {os.environ['CMT_HOOK']}")

    return msg


def main():
    parser = argparse.ArgumentParser(
        description="cmt - 写一条清楚的 commit message",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            用法示例：
              cmt.py                             交互模式
              cmt.py --check .git/COMMIT_EDITMSG  检查已有 message
              cmt.py "修复登录态失效" --type fix      快速模式
              cmt.py "新增筛选接口" --type feat --scope api
              cmt.py --guide                       显示编写指南
        """))
    parser.add_argument("summary", nargs="?", help="简短描述")
    parser.add_argument("-t", "--type", choices=[t[0] for t in TYPES], help="变动类别")
    parser.add_argument("-s", "--scope", help="影响模块")
    parser.add_argument("-b", "--body", help="正文")
    parser.add_argument("-f", "--footer", help="Footer（如 Closes #42）")
    parser.add_argument("--check", metavar="FILE", help="检查已有 commit message 文件")
    parser.add_argument("--guide", action="store_true", help="显示编写指南")
    parser.add_argument("--out", help="输出到文件")

    args = parser.parse_args()

    if args.guide:
        print_guide()
        return

    if args.check:
        try:
            with open(args.check) as f:
                content = f.read()
        except FileNotFoundError:
            print(f"文件 {args.check} 不存在")
            sys.exit(1)
        issues = check_message(content)
        if issues:
            print("commit message 检查发现以下问题：")
            for issue in issues:
                print(f"  * {issue}")
            sys.exit(1)
        else:
            print("commit message 格式检查通过")
        return

    if args.summary:
        msg_type = args.type or "feat"
        msg = format_message(msg_type, args.scope, args.summary, args.body or "", args.footer or "")
        print(msg)
        if args.out:
            with open(args.out, "w") as f:
                f.write(msg + "\n")
        return

    interactive_mode()


if __name__ == "__main__":
    main()
