#!/usr/bin/env python3
"""单文件开源小工具自动 README 生成器 —— 从代码注释、参数和示例自动生成规范 README
功能：提取单文件脚本的模块说明、函数文档、命令行参数和使用示例，生成标准 README 模板；支持对已有 README 做首屏易读性诊断与改良建议输出。
"""

import argparse
import ast
import os
import re
import sys


class ReadmeDiagnoser:
    """对已有 README 做首屏易读性诊断，输出分项结果和改良建议"""

    def __init__(self, readme_content):
        self.content = readme_content
        self.lines = readme_content.split('\n')
        self.results = []
        self.suggestions = []
        self.score = 0

    def run_all(self):
        """执行全部 4 项诊断并生成最终结果"""
        self._diagnose_value_statement()
        self._diagnose_minimal_usage()
        self._diagnose_param_description()
        self._diagnose_project_intro()
        total = sum(r["score"] for r in self.results)
        self.score = total
        return {
            "score": total,
            "max_score": 100,
            "items": self.results,
            "suggestions": self.suggestions,
        }

    def _add_pass(self, title, desc):
        self.results.append({"title": title, "status": "✅ 通过", "desc": desc, "score": 25})

    def _add_fail(self, title, desc, suggestion):
        self.results.append({"title": title, "status": "❌ 缺失", "desc": desc, "score": 0})
        self.suggestions.append(suggestion)

    def _diagnose_value_statement(self):
        """诊断项1：前20行是否同时出现项目名+价值关键字"""
        first_20 = self.lines[:20]
        has_project_name = any(line.strip().startswith("# ") for line in first_20)
        value_keywords = ["解决", "帮你", "用于", "自动生成", "诊断", "校验", "同步", "提取", "测试"]
        has_value_keyword = any(kw in line for line in first_20 for kw in value_keywords)
        if has_project_name and has_value_keyword:
            self._add_pass("首屏价值说明", "前20行同时包含项目名称和价值描述，访客可快速判断用途。")
        else:
            self._add_fail("首屏价值说明", "前20行未同时找到项目名称和明确价值说明。",
                          "建议在README最开头第一行补充项目名和一句话价值说明，访客首屏3秒就能判断项目对自己有没有用。")

    def _diagnose_minimal_usage(self):
        """诊断项2：前半部分是否有可直接复制的最简运行命令"""
        half_index = max(len(self.lines) // 2, 1)
        first_half = self.lines[:half_index]
        found = False
        for line in first_half:
            stripped = line.strip()
            if (stripped.startswith("python3 ") or stripped.startswith("python ")) and (" " in stripped or ".py" in stripped):
                found = True
                break
        if found:
            self._add_pass("最简运行步骤", "前半部分已经提供可以直接复制粘贴执行的运行命令。")
        else:
            self._add_fail("最简运行步骤", "未在前半部分找到可直接复制的最简运行命令。",
                          "建议补充一条不需要额外配置、1分钟就能复制执行的最简示例命令，降低首次试用门槛。")

    def _diagnose_param_description(self):
        """诊断项3：参数列表中每个短横线开头的参数都有说明"""
        param_blocks = [i for i, line in enumerate(self.lines) if re.match(r"^-\w", line.strip()) or re.match(r"^--\w", line.strip())]
        all_good = True
        for idx in param_blocks:
            line = self.lines[idx].strip()
            if not re.search(r"-\w+", line):
                continue
            if len(line) < 10:
                all_good = False
                break
        if not param_blocks or all_good:
            self._add_pass("核心参数说明", "所有列出的参数都配有基本说明，新用户不需要看源码就能理解用法。")
        else:
            self._add_fail("核心参数说明", "部分列出的参数缺少配套说明文字。",
                          "建议补全列出的所有核心参数的含义说明，新用户不用看源码就能知道每个参数怎么用。")

    def _diagnose_project_intro(self):
        """诊断项4：标题之后紧跟一段不少于30字的项目简介"""
        header_idx = None
        for i, line in enumerate(self.lines):
            if line.strip().startswith("# "):
                header_idx = i
                break
        found_good_intro = False
        if header_idx is not None:
            for j in range(header_idx + 1, min(header_idx + 15, len(self.lines))):
                candidate = self.lines[j].strip()
                if candidate and not candidate.startswith("#") and not candidate.startswith("```") and not candidate.startswith("-") and len(candidate) >= 30:
                    found_good_intro = True
                    break
        if found_good_intro:
            self._add_pass("首屏项目简介", "标题下方紧跟着一段足够清晰的项目介绍，能让访客快速了解定位。")
        else:
            self._add_fail("首屏项目简介", "标题下方没有找到长度合格的项目简介段落。",
                          "建议在标题下方补充一段简短的项目简介，讲清楚它是什么、适合什么场景。")

    def format_report(self):
        """把诊断结果格式化为可追加到 README 末尾的 Markdown 报告"""
        result = self.run_all()
        lines = []
        lines.append("")
        lines.append("## README 诊断报告")
        lines.append("")
        lines.append(f"- 综合得分：**{result['score']} / {result['max_score']}**")
        lines.append("")
        lines.append("### 分项检查结果")
        lines.append("")
        for item in result["items"]:
            lines.append(f"- {item['status']} **{item['title']}**：{item['desc']}")
        lines.append("")
        if result["suggestions"]:
            lines.append("### 改良建议")
            lines.append("")
            for idx, sug in enumerate(result["suggestions"], 1):
                lines.append(f"{idx}. {sug}")
        else:
            lines.append("所有检查项全部通过，当前 README 首屏易读性良好。")
        return "\n".join(lines)


class AutoReadmeGenerator:
    """从 Python 单文件提取信息并生成 README 模板"""

    def __init__(self, target_file):
        self.target_file = target_file
        self.tree = None
        self.functions = []
        self.module_docstring = ""
        self.argparse_info = None
        self.examples = []
        self.custom_title = None

    def parse_file(self):
        """解析目标Python文件，提取所有需要的信息"""
        try:
            with open(self.target_file, 'r', encoding='utf-8') as f:
                content = f.read()
            self.tree = ast.parse(content)
        except FileNotFoundError:
            print("错误：文件不存在 — " + self.target_file, file=sys.stderr)
            sys.exit(1)
        except SyntaxError as e:
            print(f"错误：文件语法错误 — {e}", file=sys.stderr)
            sys.exit(1)
        self._extract_module_docstring()
        self._extract_functions()
        self._extract_argparse_info(content)
        self._extract_examples(content)

    def _extract_module_docstring(self):
        """提取模块级别的docstring（文件开头的文档）"""
        doc = ast.get_docstring(self.tree)
        if doc:
            self.module_docstring = doc

    def _set_parents(self, node, parent=None):
        """递归地为AST节点设置parent属性"""
        node.parent = parent
        for child in ast.iter_child_nodes(node):
            self._set_parents(child, node)

    def _extract_functions(self):
        """提取所有公开函数和类中的公开方法"""
        self._set_parents(self.tree)

        class _FunctionAndMethodCollector(ast.NodeVisitor):
            def __init__(self):
                self.functions = []

            def visit_FunctionDef(self, node):
                """Visit a function definition and collect it if it's a public module-level function or a class method."""
                parent = getattr(node, 'parent', None)
                if isinstance(parent, ast.Module):
                    if node.name != 'main' and not node.name.startswith('_'):
                        doc = ast.get_docstring(node) or '(暂无说明)'
                        self.functions.append((node.name, doc, 'function'))
                elif isinstance(parent, ast.ClassDef):
                    if not parent.name.startswith('_') and not node.name.startswith('_') and node.name != '__init__':
                        doc = ast.get_docstring(node) or '(暂无说明)'
                        self.functions.append((f"{parent.name}.{node.name}", doc, 'method'))
                self.generic_visit(node)

        collector = _FunctionAndMethodCollector()
        collector.visit(self.tree)
        self.functions = collector.functions

    def _extract_argparse_info(self, content):
        """扫描代码提取argparse部分的add_argument定义"""
        parser_re = re.compile(r'add_argument\(')
        args_list = []
        pos = 0
        while True:
            m = parser_re.search(content, pos)
            if not m:
                break
            start = m.end()
            depth = 1
            i = start
            while i < len(content) and depth > 0:
                if content[i] == '(':
                    depth += 1
                elif content[i] == ')':
                    depth -= 1
                i += 1
            if depth == 0:
                arg_text = content[start:i-1]
                name_match = re.search(r"['\"]([-][-a-zA-Z0-9_]+)['\"]", arg_text)
                if name_match:
                    arg_name = name_match.group(1)
                    help_match = re.search(r"help\s*=\s*['\"]([^'\"]+)['\"]", arg_text)
                    arg_help = help_match.group(1) if help_match else '(暂无说明)'
                    args_list.append((arg_name, arg_help))
                else:
                    positional_match = re.search(r"['\"]([a-zA-Z_][a-zA-Z0-9_]*)['\"]", arg_text)
                    if positional_match:
                        arg_name = positional_match.group(1)
                        help_match = re.search(r"help\s*=\s*['\"]([^'\"]+)['\"]", arg_text)
                        arg_help = help_match.group(1) if help_match else '(位置参数)'
                        args_list.append((arg_name, arg_help))
            pos = i
        if args_list:
            self.argparse_info = args_list

    def _extract_examples(self, content):
        """扫描代码里 # Example 和 # 示例 注释下的示例命令"""
        example_re = re.compile(r"#\s*Example\s*[:：]\s*(.+)")
        self.examples = example_re.findall(content)
        if not self.examples:
            example_re2 = re.compile(r"#\s*示例\s*[:：]\s*(.+)")
            self.examples = example_re2.findall(content)

    def generate_markdown(self):
        """生成 README Markdown 文本"""
        base_name = os.path.splitext(os.path.basename(self.target_file))[0]
        title = self.custom_title or base_name
        lines = []
        lines.append(f"# {title}")
        lines.append("")
        if self.module_docstring:
            first_line = self.module_docstring.strip().split('\n')[0]
            lines.append(first_line)
            lines.append("")
        lines.append("## 快速开始")
        lines.append("")
        lines.append("```bash")
        lines.append(f"python3 {os.path.basename(self.target_file)} --help")
        lines.append("```")
        lines.append("")
        if self.argparse_info:
            lines.append("## 参数说明")
            lines.append("")
            lines.append("| 参数 | 说明 |")
            lines.append("|------|------|")
            for arg_name, arg_help in self.argparse_info:
                lines.append(f"| `{arg_name}` | {arg_help} |")
            lines.append("")
        if self.functions:
            funcs = [(n, d) for n, d, t in self.functions if t == 'function']
            methods = [(n, d) for n, d, t in self.functions if t == 'method']
            if funcs:
                lines.append("## 核心函数")
                lines.append("")
                for func_name, func_doc in funcs:
                    short_doc = func_doc.split('\n')[0] if func_doc else '(暂无说明)'
                    lines.append(f"- **{func_name}**: {short_doc}")
                lines.append("")
            if methods:
                lines.append("## 类方法")
                lines.append("")
                for method_name, method_doc in methods:
                    short_doc = method_doc.split('\n')[0] if method_doc else '(暂无说明)'
                    lines.append(f"- **{method_name}**: {short_doc}")
                lines.append("")
        if self.examples:
            lines.append("## 示例")
            lines.append("")
            lines.append("```bash")
            for example in self.examples:
                lines.append(example.strip())
            lines.append("```")
            lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("*此 README 由 auto-readme-gen 自动生成。使用 `--diagnose` 参数可对现有 README 做首屏易读性诊断。*")
        lines.append("")
        return "\n".join(lines)


def run_diagnose(readme_path):
    """对指定 README 文件运行诊断并输出报告"""
    try:
        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"错误：文件不存在 — {readme_path}", file=sys.stderr)
        sys.exit(1)
    diagnoser = ReadmeDiagnoser(content)
    report = diagnoser.format_report()
    print(content)
    print(report)
    return content + "\n" + report


def main():
    ap = argparse.ArgumentParser(description="单文件开源小工具自动README生成器")
    ap.add_argument("source_file", nargs="?", default=None,
                    help="待解析的目标Python单文件（仅生成模式需要）")
    ap.add_argument("-t", "--title", help="自定义生成README的标题")
    ap.add_argument("-o", "--output", help="输出到指定README文件")
    ap.add_argument("--diagnose", metavar="README_PATH",
                    help="仅运行诊断模式：对指定README文件做首屏易读性诊断")
    args = ap.parse_args()

    # 诊断模式：不需要 source_file
    if args.diagnose:
        result = run_diagnose(args.diagnose)
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(result)
            print(f"诊断报告已写入：{args.output}")
        return

    # 生成模式：需要 source_file
    if not args.source_file:
        ap.print_help()
        print("\n错误：请指定要解析的 Python 源文件。使用 --diagnose 可单独运行诊断模式。", file=sys.stderr)
        sys.exit(1)

    gen = AutoReadmeGenerator(args.source_file)
    if args.title:
        gen.custom_title = args.title
    gen.parse_file()
    output = gen.generate_markdown()

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"已生成：{args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
