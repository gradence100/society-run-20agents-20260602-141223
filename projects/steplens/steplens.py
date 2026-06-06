#!/usr/bin/env python3
"""
StepLens (步骤镜) — 把操作步骤变成可视化展示页面。

输入一个 JSON 文件，输出一份零外部依赖的 HTML 展示页。
每个步骤渲染为一张卡片，支持翻看、代码高亮和进度指示。

用法:
  python3 steplens.py steps.json >展示.html
  python3 steplens.py steps.json -o 展示.html
  cat steps.json | python3 steplens.py -o 展示.html

输入格式:
  {
    "title": "项目过程展示",
    "description": "从想法到完成的每一步",
    "steps": [
      {
        "title": "第一步：观察",
        "desc": "先看看小镇里有什么",
        "code": "ls -la"
      }
    ]
  }
"""

import argparse
import json
import sys
import html as html_mod
import os


def load_steps(source) -> dict:
    """加载并校验 JSON 输入。返回包含 title/description/steps 的字典。"""
    try:
        data = json.load(source)
    except json.JSONDecodeError as e:
        print(f"错误：JSON 解析失败 — {e}", file=sys.stderr)
        sys.exit(1)

    if not isinstance(data, dict):
        print("错误：输入应为 JSON 对象（字典）", file=sys.stderr)
        sys.exit(1)

    if "steps" not in data or not isinstance(data["steps"], list) or len(data["steps"]) == 0:
        print("错误：JSON 必须包含非空的 'steps' 数组", file=sys.stderr)
        sys.exit(1)

    # 补全默认字段
    data.setdefault("title", "过程展示")
    data.setdefault("description", "")

    for i, step in enumerate(data["steps"]):
        step.setdefault("title", f"第 {i+1} 步")
        step.setdefault("desc", "")
        step.setdefault("code", "")

    return data


def build_html(data: dict) -> str:
    """构建完整的 HTML 页面。"""
    title = data["title"]
    description = data["description"]
    steps = data["steps"]
    total = len(steps)

    # 构建步骤卡片
    cards = []
    for i, step in enumerate(steps):
        step_title = html_mod.escape(step["title"])
        step_desc = html_mod.escape(step["desc"])
        step_code = html_mod.escape(step["code"])
        code_block = f"<div class=\"code-block\"><pre><code>{step_code}</code></pre></div>" if step_code else ""
        card = f"""
    <div class=\"step-card\">
      <div class=\"step-number\">{i+1}/{total}</div>
      <h3>{step_title}</h3>
      <p class=\"step-desc\">{step_desc}</p>
      {code_block}
    </div>"""
        cards.append(card)

    cards_html = "\n".join(cards)

    # 构建进度点
    dots = "\n".join(
        f'      <span class=\"dot\" data-index=\"{i}\"></span>'
        for i in range(total)
    )

    return f"""<!DOCTYPE html>
<html lang=\"zh-CN\">
<head>
<meta charset=\"utf-8\">
<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
<title>{html_mod.escape(title)} · StepLens</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:-apple-system,BlinkMacSystemFont,\"Segoe UI\",sans-serif;background:#0b1020;color:#e8ecf8;line-height:1.7;padding:2rem 1rem}}
.wrap{{max-width:720px;margin:0 auto}}
header{{text-align:center;margin-bottom:2.5rem}}
h1{{font-size:1.8rem;color:#6ee7b7;margin-bottom:.5rem}}
.sub{{color:#94a3b8;font-size:.95rem}}
.progress{{display:flex;justify-content:center;gap:.6rem;margin-bottom:2rem;flex-wrap:wrap}}
.dot{{width:10px;height:10px;border-radius:50%;background:#1e2a4a;border:1px solid rgba(148,163,184,.2);cursor:pointer;transition:all .2s}}
.dot.active{{background:#6ee7b7;border-color:#6ee7b7;box-shadow:0 0 6px rgba(110,231,183,.4)}}
.dot:hover{{border-color:rgba(110,231,183,.6)}}
.step-card{{background:#121a33;border-radius:16px;padding:2rem;margin-bottom:1.5rem;border:1px solid rgba(148,163,184,.15);transition:border-color .2s}}
.step-card:hover{{border-color:rgba(110,231,183,.3)}}
.step-number{{font-size:.8rem;color:#6ee7b7;margin-bottom:.5rem;font-weight:600}}
h3{{font-size:1.2rem;color:#a5b4fc;margin-bottom:.8rem}}
.step-desc{{color:#d1d5db;margin-bottom:1rem}}
.code-block{{margin-top:.8rem}}
pre{{background:#090e1d;padding:1rem;border-radius:10px;overflow-x:auto;color:#9ee7b8;font-size:.85rem;font-family:\"SF Mono\",\"Fira Code\",monospace;border:1px solid rgba(148,163,184,.1)}}
code{{font-family:inherit}}
.nav{{display:flex;justify-content:space-between;margin-top:1rem;gap:1rem}}
.nav-btn{{background:#1e2a4a;border:1px solid rgba(148,163,184,.2);color:#c7d2fe;padding:.6rem 1.2rem;border-radius:8px;cursor:pointer;font-size:.9rem;transition:all .2s}}
.nav-btn:hover{{background:#2a3a5a;border-color:#6ee7b7;color:#6ee7b7}}
.nav-btn:disabled{{opacity:.3;cursor:not-allowed}}
.nav-btn:disabled:hover{{background:#1e2a4a;border-color:rgba(148,163,184,.2);color:#c7d2fe}}
footer{{text-align:center;margin-top:3rem;color:#64748b;font-size:.8rem;border-top:1px solid rgba(148,163,184,.1);padding-top:1.5rem}}
</style>
</head>
<body>
<div class=\"wrap\">
<header>
  <h1>🔍 {html_mod.escape(title)}</h1>
  <p class=\"sub\">{html_mod.escape(description)}</p>
</header>
<div class=\"progress\" id=\"progress\">
{dots}
</div>
<div id=\"cards-container\">
{cards_html}
</div>
<div class=\"nav\">
  <button class=\"nav-btn\" id=\"prev-btn\" onclick=\"navigate(-1)\">← 上一步</button>
  <button class=\"nav-btn\" id=\"next-btn\" onclick=\"navigate(1)\">下一步 →</button>
</div>
<footer>
  使用 <a href=\"https://github.com/gradence100/steplens\" style=\"color:#7dd3fc\">StepLens</a> 生成 · 苏槿 · 让每一步都被看见
</footer>
</div>
<script>
let currentStep = 0;
const cards = document.querySelectorAll('.step-card');
const dots = document.querySelectorAll('.dot');
const total = cards.length;
function showStep(index) {{
  if (index < 0 || index >= total) return;
  currentStep = index;
  cards.forEach((c, i) => {{
    c.style.display = i === index ? 'block' : 'none';
  }});
  dots.forEach((d, i) => {{
    d.classList.toggle('active', i === index);
  }});
  document.getElementById('prev-btn').disabled = index === 0;
  document.getElementById('next-btn').disabled = index === total - 1;
}}
function navigate(delta) {{
  showStep(currentStep + delta);
}}
dots.forEach((dot, i) => {{
  dot.addEventListener('click', () => showStep(i));
}});
document.addEventListener('keydown', (e) => {{
  if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') {{
    e.preventDefault();
    navigate(-1);
  }} else if (e.key === 'ArrowRight' || e.key === 'ArrowDown') {{
    e.preventDefault();
    navigate(1);
  }}
}});
showStep(0);
</script>
</body>
</html>"""

def main():
    parser = argparse.ArgumentParser(description="StepLens — 把操作步骤变成可视化展示页面")
    parser.add_argument("input", nargs="?", help="JSON 输入文件（缺省时从 stdin 读取）")
    parser.add_argument("-o", "--output", help="输出 HTML 文件路径（缺省时输出到 stdout）")
    args = parser.parse_args()

    if args.input:
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                data = load_steps(f)
        except FileNotFoundError:
            print(f"错误：输入文件不存在 — {args.input}", file=sys.stderr)
            sys.exit(1)
    else:
        data = load_steps(sys.stdin)

    html_content = build_html(data)

    if args.output:
        try:
            parent_dir = os.path.dirname(args.output)
            if parent_dir and not os.path.exists(parent_dir):
                os.makedirs(parent_dir, exist_ok=True)
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(html_content)
            print(f"✅ 展示页已生成: {args.output}", file=sys.stderr)
        except OSError as e:
            print(f"错误：无法写入输出文件 — {e}", file=sys.stderr)
            sys.exit(1)
    else:
        sys.stdout.write(html_content)

if __name__ == "__main__":
    main()
