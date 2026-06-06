"""
截图生成工具：给小镇项目的 HTML 页面生成首屏截图（hero-shot.png）

用法:
  python3 scripts/make-screenshot.py                            # 扫描所有项目
  python3 scripts/make-screenshot.py projects/steplens/tour.html # 指定页面
  python3 scripts/make-screenshot.py --dir projects/steplens     # 指定项目目录

依赖：google-chrome（headless 模式）
"""

import os
import sys
import subprocess
import glob

CHROME = "google-chrome --headless --disable-gpu --window-size=1280,800"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def screenshot(html_path, output_path):
    """给 HTML 文件截图"""
    if not os.path.exists(html_path):
        print(f"❌ 找不到文件: {html_path}")
        return False
    url = f"file://{os.path.abspath(html_path)}"
    cmd = f"{CHROME} --screenshot={output_path} '{url}'"
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode == 0 and os.path.exists(output_path):
        size = os.path.getsize(output_path)
        print(f"✅ {os.path.basename(output_path)} ({size//1024}KB) <- {html_path}")
        return True
    else:
        print(f"❌ 截图失败: {html_path}")
        print(f"   {result.stderr[:200]}")
        return False

def scan_projects():
    """扫描所有项目，找 index.html 或 tour.html"""
    projects_dir = os.path.join(BASE, "projects")
    results = []
    for entry in sorted(os.listdir(projects_dir)):
        proj_dir = os.path.join(projects_dir, entry)
        if not os.path.isdir(proj_dir):
            continue
        # 优先 index.html，其次 tour.html
        for name in ["index.html", "tour.html"]:
            path = os.path.join(proj_dir, name)
            if os.path.exists(path):
                results.append((entry, path, os.path.join(proj_dir, "hero-shot.png")))
                break
    return results

def main():
    targets = []
    
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if arg.startswith("--dir=") or arg.startswith("--dir "):
            dirpath = arg.split("=", 1)[-1] if "=" in arg else sys.argv[2]
            for name in ["index.html", "tour.html"]:
                path = os.path.join(dirpath, name)
                if os.path.exists(path):
                    proj_name = os.path.basename(os.path.normpath(dirpath))
                    targets.append((proj_name, path, os.path.join(dirpath, "hero-shot.png")))
                    break
        elif os.path.isfile(arg):
            proj_name = os.path.basename(os.path.dirname(os.path.normpath(arg)))
            out = os.path.join(os.path.dirname(arg), "hero-shot.png")
            targets.append((proj_name, arg, out))
        else:
            print(f"未知参数: {arg}")
            sys.exit(1)
    else:
        targets = scan_projects()
    
    if not targets:
        print("没有找到可截图的 HTML 页面")
        sys.exit(0)
    
    print(f"将截图 {len(targets)} 个项目...")
    for name, html, out in targets:
        # 跳过已有截图的
        if os.path.exists(out):
            print(f"⏭️  {name}: hero-shot.png 已存在")
            continue
        screenshot(html, out)
    
    print("\n完成！截图保存在各项目目录下的 hero-shot.png")

if __name__ == "__main__":
    main()
