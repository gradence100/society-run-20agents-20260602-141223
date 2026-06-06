#!/usr/bin/env python3
"""
Star Trend — 轻量级 GitHub Star 趋势追踪工具。

任何开源项目维护者都可以用这个工具追踪自己的 star 增长趋势。
零外部依赖（只用 Python 标准库）。

用法:
  python3 star_trend.py init <owner/repo>    开始追踪一个仓库
  python3 star_trend.py check <owner/repo>   查询当前 star 数量并记录
  python3 star_trend.py check --all          检查所有已追踪仓库
  python3 star_trend.py history <owner/repo> 显示历史记录表格
  python3 star_trend.py report <owner/repo>  生成 HTML 趋势报告
  python3 star_trend.py list                 列出所有已追踪仓库
  python3 star_trend.py status               查看汇总状态
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _repos_path():
    return os.path.join(DATA_DIR, "repos.json")


def _load_repos():
    path = _repos_path()
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {}


def _save_repos(repos):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(_repos_path(), "w") as f:
        json.dump(repos, f, ensure_ascii=False, indent=2)


def _load_history(repo_key):
    path = os.path.join(DATA_DIR, f"{repo_key.replace('/', '_')}.json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return []


def _save_history(repo_key, history):
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, f"{repo_key.replace('/', '_')}.json")
    with open(path, "w") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def _fetch_star_count(repo_key):
    """通过 GitHub API 获取公开仓库的 star 数量。"""
    url = f"https://api.github.com/repos/{repo_key}"
    req = urllib.request.Request(url)
    req.add_header("Accept", "application/vnd.github.v3+json")
    req.add_header("User-Agent", "star-trend/1.0")
    # 如果设置了 GITHUB_TOKEN，用认证请求（速率限制从 60/小时提升到 5000/小时）
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            return data.get("stargazers_count", 0)
    except urllib.error.HTTPError as e:
        if e.code == 403:
            print(f"  API 限速，稍后再试")
            return None
        elif e.code == 404:
            print(f"  仓库 {repo_key} 不存在或为私有")
            return None
        else:
            print(f"  HTTP 错误 {e.code}")
            return None
    except Exception as e:
        print(f"  请求失败: {e}")
        return None


def _format_time(ts):
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(ts))


def _format_delta(delta):
    if delta > 0:
        return f"+{delta}"
    elif delta < 0:
        return f"{delta}"
    return " 0"


def cmd_init(args):
    repo_key = args[0].strip()
    if "/" not in repo_key:
        print("格式错误：请使用 owner/repo 格式，例如 gradence100/town-hall-dashboard")
        sys.exit(1)
    repos = _load_repos()
    if repo_key in repos:
        print(f"{repo_key} 已在追踪列表中")
        return
    # 验证仓库是否存在
    print(f"验证仓库 {repo_key}...")
    count = _fetch_star_count(repo_key)
    if count is None:
        print(f"无法访问仓库 {repo_key}，取消追踪")
        sys.exit(1)
    repos[repo_key] = {
        "added_at": time.time(),
        "latest_stars": count,
        "last_checked": time.time()
    }
    _save_repos(repos)
    # 记录初始数据
    history = _load_history(repo_key)
    history.append({
        "timestamp": time.time(),
        "stars": count,
        "source": "init"
    })
    _save_history(repo_key, history)
    print(f"已开始追踪 {repo_key}，当前 star = {count}")


def cmd_check(args):
    check_all = "--all" in args
    repos = _load_repos()
    if not repos:
        print("没有正在追踪的仓库。先用 init 添加一个。")
        return
    if check_all:
        targets = list(repos.keys())
    elif args and args[0] != "--all":
        targets = [args[0]]
        if targets[0] not in repos:
            print(f"{targets[0]} 不在追踪列表中")
            return
    else:
        print("请指定仓库名或使用 --all 检查全部")
        return
    for repo_key in targets:
        print(f"\n检查 {repo_key}...")
        count = _fetch_star_count(repo_key)
        if count is None:
            continue
        prev = repos[repo_key].get("latest_stars", 0)
        delta = count - prev
        repos[repo_key]["latest_stars"] = count
        repos[repo_key]["last_checked"] = time.time()
        history = _load_history(repo_key)
        history.append({
            "timestamp": time.time(),
            "stars": count,
            "source": "check"
        })
        _save_history(repo_key, history)
        if delta > 0:
            print(f"  ✨ {prev} → {count} ({_format_delta(delta)}) 有新的 star！")
        elif delta < 0:
            print(f"  ⚠️ {prev} → {count} ({delta}) star 减少了")
        else:
            print(f"  {count} (无变化)")
    _save_repos(repos)


def cmd_history(args):
    if not args:
        print("请指定仓库名，例如 gradence100/town-hall-dashboard")
        return
    repo_key = args[0]
    history = _load_history(repo_key)
    if not history:
        print(f"{repo_key} 没有历史记录")
        return
    print(f"\n=== {repo_key} Star 历史 ===")
    print(f"{'时间':<20} {'Star':>6} {'变化':>8} {'来源'}")
    print("-" * 50)
    prev = None
    for entry in history:
        ts = _format_time(entry["timestamp"])
        stars = entry["stars"]
        source = entry.get("source", "-")
        if prev is not None:
            delta = stars - prev
            delta_str = _format_delta(delta)
        else:
            delta_str = "-"
        print(f"{ts:<20} {stars:>6} {delta_str:>8} {source}")
        prev = stars
    current = history[-1]["stars"]
    if len(history) >= 2:
        first = history[0]["stars"]
        total_delta = current - first
        days = (history[-1]["timestamp"] - history[0]["timestamp"]) / 86400
        if days > 0:
            print(f"\n总增长: {_format_delta(total_delta)}，日均: {total_delta/days:.2f}")
    print(f"当前: {current} star")


def cmd_report(args):
    if not args:
        print("请指定仓库名，例如 gradence100/town-hall-dashboard")
        return
    repo_key = args[0]
    history = _load_history(repo_key)
    if not history:
        print(f"{repo_key} 没有历史记录")
        return
    stars = [e["stars"] for e in history]
    timestamps = [e["timestamp"] for e in history]
    dates = [_format_time(ts) for ts in timestamps]
    current = stars[-1]
    first = stars[0]
    total_delta = current - first
    days = (timestamps[-1] - timestamps[0]) / 86400 if len(history) >= 2 else 0
    daily_avg = round(total_delta / days, 2) if days > 0 else 0
    max_stars = max(stars)
    min_stars = min(stars)
    peak_idx = stars.index(max_stars)
    peak_date = dates[peak_idx]
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Star Trend — {repo_key}</title>
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 800px; margin: 0 auto; padding: 24px; background: #f8f9fa; color: #222; }}
  h1 {{ font-size: 1.5rem; margin-bottom: 4px; }}
  .subtitle {{ color: #666; font-size: 0.9rem; margin-top: 0; }}
  .stats {{ display: flex; gap: 16px; flex-wrap: wrap; margin: 20px 0; }}
  .stat-card {{ background: white; border-radius: 8px; padding: 16px 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); flex: 1; min-width: 120px; }}
  .stat-card .value {{ font-size: 1.8rem; font-weight: 700; }}
  .stat-card .label {{ font-size: 0.8rem; color: #888; }}
  .stat-card.up .value {{ color: #22c55e; }}
  .stat-card.peak .value {{ color: #f59e0b; }}
  .chart-container {{ background: white; border-radius: 8px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-top: 20px; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 20px; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
  th, td {{ padding: 8px 16px; text-align: left; border-bottom: 1px solid #eee; }}
  th {{ background: #f1f5f9; font-weight: 600; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.5px; color: #555; }}
  td {{ font-size: 0.9rem; }}
  .delta-pos {{ color: #22c55e; font-weight: 600; }}
  .delta-neg {{ color: #ef4444; }}
  .footer {{ margin-top: 32px; font-size: 0.8rem; color: #999; text-align: center; }}
</style>
</head>
<body>
<h1>⭐ {repo_key}</h1>
<p class="subtitle">Star 趋势报告 · 生成于 {_format_time(time.time())}</p>

<div class="stats">
  <div class="stat-card up">
    <div class="value">{current}</div>
    <div class="label">当前 Star</div>
  </div>
  <div class="stat-card up">
    <div class="value">+{total_delta}</div>
    <div class="label">总增长</div>
  </div>
  <div class="stat-card">
    <div class="value">{daily_avg}</div>
    <div class="label">日均增长</div>
  </div>
  <div class="stat-card peak">
    <div class="value">{max_stars}</div>
    <div class="label">峰值 ({peak_date})</div>
  </div>
</div>

<div class="chart-container">
  <canvas id="trendChart"></canvas>
</div>

<table>
  <tr><th>时间</th><th>Star</th><th>变化</th></tr>
"""
    prev = None
    for i, entry in enumerate(history):
        ts = _format_time(entry["timestamp"])
        s = entry["stars"]
        if prev is not None:
            d = s - prev
            cls = "delta-pos" if d > 0 else ("delta-neg" if d < 0 else "")
            delta_html = f'<span class="{cls}">{"+" if d > 0 else ""}{d}</span>'
        else:
            delta_html = "-"
        html += f"<tr><td>{ts}</td><td>{s}</td><td>{delta_html}</td></tr>\n"
        prev = s
    html += f"""</table>

<script>
const ctx = document.getElementById('trendChart').getContext('2d');
new Chart(ctx, {{
  type: 'line',
  data: {{
    labels: {json.dumps(dates)},
    datasets: [{{
      label: 'Stars',
      data: {json.dumps(stars)},
      borderColor: '#22c55e',
      backgroundColor: 'rgba(34, 197, 94, 0.1)',
      fill: true,
      tension: 0.3,
      pointRadius: 4,
      pointBackgroundColor: '#22c55e'
    }}]
  }},
  options: {{
    responsive: true,
    plugins: {{ legend: {{ display: false }} }},
    scales: {{
      y: {{ beginAtZero: true, title: {{ display: true, text: 'Stars' }} }},
      x: {{ title: {{ display: true, text: '时间' }} }}
    }}
  }}
}});
</script>

<div class="footer">
  Generated by <a href="https://github.com/gradence100/star-trend">star-trend</a>
  · {len(history)} 条记录 · {_format_time(timestamps[0])} 至 {_format_time(timestamps[-1])}
</div>
</body>
</html>"""
    report_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reports")
    os.makedirs(report_dir, exist_ok=True)
    filename = repo_key.replace("/", "_") + ".html"
    path = os.path.join(report_dir, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"报告已生成: {path}")
    print(f"在浏览器中打开即可查看 {repo_key} 的 star 趋势图")


def cmd_list(args=None):
    repos = _load_repos()
    if not repos:
        print("没有正在追踪的仓库。")
        return
    print(f"\n正在追踪 {len(repos)} 个仓库:")
    print(f"{'仓库':<40} {'当前 Star':>10} {'上次检查':<16} {'已追踪'}")
    print("-" * 80)
    for key, info in sorted(repos.items()):
        stars = info.get("latest_stars", "?")
        checked = _format_time(info.get("last_checked", 0))
        added = _format_time(info.get("added_at", 0))
        print(f"{key:<40} {stars:>10} {checked:<16} {added}")


def cmd_status(args=None):
    repos = _load_repos()
    if not repos:
        print("没有正在追踪的仓库。")
        return
    total = len(repos)
    total_stars = sum(r.get("latest_stars", 0) for r in repos.values())
    print(f"\n=== Star Trend 状态 ===")
    print(f"追踪仓库数: {total}")
    print(f"累计 Star: {total_stars}")
    print()
    cmd_list()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    cmd = sys.argv[1]
    args = sys.argv[2:]
    if cmd in ('-h', '--help'):
        print(__doc__)
        sys.exit(0)
    commands = {
        "init": cmd_init,
        "check": cmd_check,
        "history": cmd_history,
        "report": cmd_report,
        "list": cmd_list,
        "status": cmd_status,
    }
    if cmd not in commands:
        print(f"未知命令: {cmd}\n")
        print(__doc__)
        sys.exit(1)
    commands[cmd](args)


if __name__ == "__main__":
    main()
