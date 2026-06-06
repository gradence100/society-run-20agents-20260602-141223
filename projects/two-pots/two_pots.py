#!/usr/bin/env python3
"""
two-pots: A minimal controlled-experiment runner.

Run two commands side by side and compare their results.
Inspired by the childhood habit of planting two identical pots
and changing only one condition.

Usage:
    python two_pots.py "command A" "command B"
    python two_pots.py --name "My Experiment" --cmd-a "sleep 1" --cmd-b "sleep 2"
    python two_pots.py --html --name "Report" "cmd_a" "cmd_b"
    python two_pots.py --diff "echo A out" "echo B out"
"""

import argparse
import difflib
import subprocess
import sys
import time


def run(cmd: str, label: str) -> dict:
    """Run a single shell command and collect metrics."""
    start = time.time()
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=300,
        )
        elapsed = time.time() - start
        return {
            "label": label,
            "command": cmd,
            "exit_code": result.returncode,
            "elapsed_sec": round(elapsed, 4),
            "stdout": result.stdout,
            "stderr": result.stderr,
            "stdout_lines": len(result.stdout.splitlines()),
            "stderr_lines": len(result.stderr.splitlines()),
            "timed_out": False,
        }
    except subprocess.TimeoutExpired:
        elapsed = time.time() - start
        return {
            "label": label,
            "command": cmd,
            "exit_code": -1,
            "elapsed_sec": round(elapsed, 4),
            "stdout": "",
            "stderr": "(timed out after 300s)",
            "stdout_lines": 0,
            "stderr_lines": 1,
            "timed_out": True,
        }


def run_repeat(cmd: str, label: str, repeats: int) -> list[dict]:
    """Run a command N times, returning a list of result dicts."""
    return [run(cmd, label) for _ in range(repeats)]


def aggregate_metrics(results: list[dict]) -> dict:
    """Aggregate numeric metrics across multiple runs: mean, std, min, max, median, P90."""
    import statistics
    from collections import Counter
    n = len(results)
    elapsed = [r["elapsed_sec"] for r in results]
    stdout_l = [r["stdout_lines"] for r in results]
    stderr_l = [r["stderr_lines"] for r in results]
    exit_codes = [r["exit_code"] for r in results]
    mode_exit = Counter(exit_codes).most_common(1)[0][0]
    sorted_elapsed = sorted(elapsed)
    median_elapsed = statistics.median(sorted_elapsed)
    # P90: 90th percentile with linear interpolation
    if n == 1:
        p90_elapsed = sorted_elapsed[0]
    else:
        idx = 0.9 * (n - 1)
        lo = int(idx)
        hi = min(lo + 1, n - 1)
        frac = idx - lo
        p90_elapsed = sorted_elapsed[lo] + frac * (sorted_elapsed[hi] - sorted_elapsed[lo])
    return {
        "n": n,
        "exit_code_mode": mode_exit,
        "exit_code_unique": sorted(set(exit_codes)),
        "elapsed_sec_mean": round(statistics.mean(elapsed), 4),
        "elapsed_sec_stdev": round(statistics.stdev(elapsed), 4) if n > 1 else 0.0,
        "elapsed_sec_min": round(min(elapsed), 4),
        "elapsed_sec_max": round(max(elapsed), 4),
        "elapsed_sec_median": round(median_elapsed, 4),
        "elapsed_sec_p90": round(p90_elapsed, 4),
        "stdout_lines_mean": round(statistics.mean(stdout_l), 2),
        "stdout_lines_stdev": round(statistics.stdev(stdout_l), 2) if n > 1 else 0.0,
        "stdout_lines_min": min(stdout_l),
        "stdout_lines_max": max(stdout_l),
        "stderr_lines_mean": round(statistics.mean(stderr_l), 2),
        "stderr_lines_stdev": round(statistics.stdev(stderr_l), 2) if n > 1 else 0.0,
        "timed_out_any": any(r["timed_out"] for r in results),
        "timed_out_count": sum(1 for r in results if r["timed_out"]),
    }


def format_aggregated(a_agg: dict, b_agg: dict, name: str = "", first_a: dict = None, first_b: dict = None) -> str:
    """Format aggregated multi-trial results as a readable table."""
    lines = []
    if name:
        lines.append(f"Experiment: {name}  (n={a_agg['n']} trials)")
        lines.append("")
    header = f"{'Metric':<28} {'A mean±std':<24} {'B mean±std':<24} {'Delta mean'}"
    lines.append(header)
    lines.append("-" * 100)
    ec_delta = "same" if a_agg["exit_code_mode"] == b_agg["exit_code_mode"] else f"{a_agg['exit_code_mode']} -> {b_agg['exit_code_mode']}"
    a_ec = str(a_agg["exit_code_mode"])
    b_ec = str(b_agg["exit_code_mode"])
    if len(a_agg["exit_code_unique"]) > 1:
        a_ec += f" (varied: {a_agg['exit_code_unique']})"
    if len(b_agg["exit_code_unique"]) > 1:
        b_ec += f" (varied: {b_agg['exit_code_unique']})"
    lines.append(f"{'Exit code (mode)':<28} {a_ec:<24} {b_ec:<24} {ec_delta}")
    delta_mean = b_agg["elapsed_sec_mean"] - a_agg["elapsed_sec_mean"]
    delta_pct = ((b_agg["elapsed_sec_mean"] - a_agg["elapsed_sec_mean"]) / a_agg["elapsed_sec_mean"] * 100) if a_agg["elapsed_sec_mean"] > 0 else 0
    a_t = f"{a_agg['elapsed_sec_mean']} ± {a_agg['elapsed_sec_stdev']}s"
    b_t = f"{b_agg['elapsed_sec_mean']} ± {b_agg['elapsed_sec_stdev']}s"
    lines.append(f"{'Run time (s) mean±std':<28} {a_t:<24} {b_t:<24} {delta_mean:+.4f}s ({delta_pct:+.1f}%)")
    lines.append(f"{'  range':<28} {f'[{a_agg["elapsed_sec_min"]}, {a_agg["elapsed_sec_max"]}]':<24} {f'[{b_agg["elapsed_sec_min"]}, {b_agg["elapsed_sec_max"]}]':<24} {'':24}")
    lines.append(f"{'  median (P50)':<28} {f'{a_agg["elapsed_sec_median"]}s':<24} {f'{b_agg["elapsed_sec_median"]}s':<24} {'':24}")
    lines.append(f"{'  P90':<28} {f'{a_agg["elapsed_sec_p90"]}s':<24} {f'{b_agg["elapsed_sec_p90"]}s':<24} {'':24}")
    delta_sl = b_agg["stdout_lines_mean"] - a_agg["stdout_lines_mean"]
    a_sl = f"{a_agg['stdout_lines_mean']} ± {a_agg['stdout_lines_stdev']}"
    b_sl = f"{b_agg['stdout_lines_mean']} ± {b_agg['stdout_lines_stdev']}"
    lines.append(f"{'Stdout lines mean±std':<28} {a_sl:<24} {b_sl:<24} {delta_sl:+.2f}")
    delta_el = b_agg["stderr_lines_mean"] - a_agg["stderr_lines_mean"]
    a_el = f"{a_agg['stderr_lines_mean']} ± {a_agg['stderr_lines_stdev']}"
    b_el = f"{b_agg['stderr_lines_mean']} ± {b_agg['stderr_lines_stdev']}"
    lines.append(f"{'Stderr lines mean±std':<28} {a_el:<24} {b_el:<24} {delta_el:+.2f}")
    lines.append(f"{'Timed out':<28} {f'{a_agg["timed_out_count"]}/{a_agg["n"]}':<24} {f'{b_agg["timed_out_count"]}/{b_agg["n"]}':<24} {'':24}")
    lines.append("")
    def _preview(text: str, max_lines: int = 5) -> str:
        lst = text.splitlines()
        if not lst:
            return "(empty)"
        r = "\n".join(lst[:max_lines])
        if len(lst) > max_lines:
            r += f"\n... ({len(lst) - max_lines} more lines)"
        return r
    if first_a:
        lines.append("--- Stdout preview (first 5 lines) ---")
        lines.append(f"[A] {first_a.get('label', 'A')}: {_preview(first_a.get('stdout', ''))}")
        lines.append(f"[B] {first_b.get('label', 'B')}: {_preview(first_b.get('stdout', ''))}")
    else:
        lines.append("(use --json for full per-trial data)")
    lines.append("")
    return "\n".join(lines)


def format_table(results: list[dict], name: str = "") -> str:
    """Format comparison results as a readable table."""
    a, b = results[0], results[1]
    lines = []
    if name:
        lines.append(f"Experiment: {name}")
        lines.append("")

    lines.append(f"{'Metric':<25} {'A':<30} {'B':<30} {'Delta'}")
    lines.append("-" * 110)

    # Exit code
    delta_exit = "same" if a["exit_code"] == b["exit_code"] else f"{a['exit_code']} -> {b['exit_code']}"
    lines.append(f"{'Exit code':<25} {str(a['exit_code']):<30} {str(b['exit_code']):<30} {delta_exit}")

    # Elapsed time
    delta_t = b["elapsed_sec"] - a["elapsed_sec"]
    delta_pct = ((b["elapsed_sec"] - a["elapsed_sec"]) / a["elapsed_sec"] * 100) if a["elapsed_sec"] > 0 else 0
    delta_str = f"{delta_t:+.4f}s ({delta_pct:+.1f}%)"
    lines.append(f"{'Run time (s)':<25} {str(a['elapsed_sec']):<30} {str(b['elapsed_sec']):<30} {delta_str}")

    # Stdout lines
    delta_lines = b["stdout_lines"] - a["stdout_lines"]
    delta_ls = f"{delta_lines:+d}" if delta_lines != 0 else "same"
    lines.append(f"{'Stdout lines':<25} {str(a['stdout_lines']):<30} {str(b['stdout_lines']):<30} {delta_ls}")

    # Stderr lines
    delta_el = b["stderr_lines"] - a["stderr_lines"]
    delta_es = f"{delta_el:+d}" if delta_el != 0 else "same"
    lines.append(f"{'Stderr lines':<25} {str(a['stderr_lines']):<30} {str(b['stderr_lines']):<30} {delta_es}")

    # Timed out
    lines.append(f"{'Timed out':<25} {str(a['timed_out']):<30} {str(b['timed_out']):<30} {'same' if a['timed_out'] == b['timed_out'] else 'CHANGED'}")

    lines.append("")

    # Stdout preview
    def preview(text: str, max_lines: int = 5) -> str:
        lines_list = text.splitlines()
        if not lines_list:
            return "(empty)"
        preview_lines = lines_list[:max_lines]
        result = "\n".join(preview_lines)
        if len(lines_list) > max_lines:
            result += f"\n... ({len(lines_list) - max_lines} more lines)"
        return result

    lines.append("--- Stdout preview (first 5 lines) ---")
    lines.append(f"[A] {a['label']}:")
    lines.append(preview(a["stdout"]))
    lines.append(f"")
    lines.append(f"[B] {b['label']}:")
    lines.append(preview(b["stdout"]))

    if a["stderr"] or b["stderr"]:
        lines.append("")
        lines.append("--- Stderr ---")
        if a["stderr"]:
            lines.append(f"[A] {a['label']}: {a['stderr'][:200]}")
        if b["stderr"]:
            lines.append(f"[B] {b['label']}: {b['stderr'][:200]}")

    return "\n".join(lines)


def format_diff(a: dict, b: dict) -> str:
    """Show unified diff between stdout of command A and B."""
    a_lines = a["stdout"].splitlines(keepends=True)
    b_lines = b["stdout"].splitlines(keepends=True)
    diff = difflib.unified_diff(
        a_lines, b_lines,
        fromfile=f"A: {a['command'][:50]}",
        tofile=f"B: {b['command'][:50]}",
        lineterm="",
    )
    result = "\n".join(diff)
    if not result:
        return "[identical stdout - no differences]"
    return result


def build_html(a: dict, b: dict, name: str = "", repeat_data: dict = None) -> str:
    """Generate a zero-dependency HTML report from experiment results."""
    def esc(text):
        return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

    cmd_a = esc(a.get("command", "A")[:80])
    cmd_b = esc(b.get("command", "B")[:80])
    exp_name = esc(name) if name else "Experiment"
    title = esc(name) if name else "Two-Pots Experiment Report"

    if repeat_data:
        a_agg = repeat_data["A"]
        b_agg = repeat_data["B"]
        n = a_agg["n"]
        rows = ""
        rows += f"<tr><td>Exit code (mode)</td><td>{a_agg['exit_code_mode']}</td><td>{b_agg['exit_code_mode']}</td></tr>\n"
        delta_t = b_agg["elapsed_sec_mean"] - a_agg["elapsed_sec_mean"]
        delta_pct = ((b_agg["elapsed_sec_mean"] - a_agg["elapsed_sec_mean"]) / a_agg["elapsed_sec_mean"] * 100) if a_agg["elapsed_sec_mean"] > 0 else 0
        rows += f"<tr><td>Run time mean +/- std</td><td>{a_agg['elapsed_sec_mean']} +/- {a_agg['elapsed_sec_stdev']}s</td><td>{b_agg['elapsed_sec_mean']} +/- {b_agg['elapsed_sec_stdev']}s</td></tr>\n"
        rows += f"<tr><td>Delta</td><td colspan='2'>{delta_t:+.4f}s ({delta_pct:+.1f}%)</td></tr>\n"
        rows += f"<tr><td>Stdout lines</td><td>{a_agg['stdout_lines_mean']} +/- {a_agg['stdout_lines_stdev']}</td><td>{b_agg['stdout_lines_mean']} +/- {b_agg['stdout_lines_stdev']}</td></tr>\n"
        trials_label = f" (n={n})"
        stdout_a = "(multiple trials, use --json for details)"
        stdout_b = "(multiple trials, use --json for details)"
    else:
        rows = ""
        de = "same" if a["exit_code"] == b["exit_code"] else f"{a['exit_code']} -> {b['exit_code']}"
        rows += f"<tr><td>Exit code</td><td>{a['exit_code']}</td><td>{b['exit_code']}</td><td>{de}</td></tr>\n"
        dt = b["elapsed_sec"] - a["elapsed_sec"]
        dp = ((b["elapsed_sec"] - a["elapsed_sec"]) / a["elapsed_sec"] * 100) if a["elapsed_sec"] > 0 else 0
        rows += f"<tr><td>Run time</td><td>{a['elapsed_sec']}s</td><td>{b['elapsed_sec']}s</td><td>{dt:+.4f}s ({dp:+.1f}%)</td></tr>\n"
        dl = b["stdout_lines"] - a["stdout_lines"]
        ds = f"{dl:+d}" if dl != 0 else "same"
        rows += f"<tr><td>Stdout lines</td><td>{a['stdout_lines']}</td><td>{b['stdout_lines']}</td><td>{ds}</td></tr>\n"
        del2 = b["stderr_lines"] - a["stderr_lines"]
        des = f"{del2:+d}" if del2 != 0 else "same"
        rows += f"<tr><td>Stderr lines</td><td>{a['stderr_lines']}</td><td>{b['stderr_lines']}</td><td>{des}</td></tr>\n"
        trials_label = ""
        stdout_a = esc(a["stdout"][:2000])
        stdout_b = esc(b["stdout"][:2000])

    _now = __import__("time").strftime("%Y-%m-%d %H:%M:%S")
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 960px; margin: 2em auto; padding: 0 1em; background: #fafafa; color: #1a1a1a; }}
  h1 {{ font-size: 1.5em; border-bottom: 2px solid #e0e0e0; padding-bottom: 0.3em; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1em 0; }}
  th, td {{ text-align: left; padding: 8px 12px; border-bottom: 1px solid #e0e0e0; }}
  th {{ background: #f0f0f0; font-weight: 600; }}
  tr:hover td {{ background: #f5f5f5; }}
  .cmd {{ font-family: "SFMono-Regular", Consolas, "Liberation Mono", monospace; background: #f0f0f0; padding: 0.2em 0.4em; border-radius: 3px; font-size: 0.9em; }}
  pre {{ background: #f5f5f5; padding: 1em; border-radius: 4px; overflow-x: auto; font-size: 0.85em; }}
  .meta {{ color: #666; font-size: 0.85em; }}
</style>
</head>
<body>
<h1>\U0001f33f {exp_name}{trials_label}</h1>
<p class="meta">Generated by two-pots \u00b7 {_now}</p>

<h2>Commands</h2>
<table>
<tr><th>Label</th><th>Command</th></tr>
<tr><td><strong>A</strong></td><td><span class="cmd">{cmd_a}</span></td></tr>
<tr><td><strong>B</strong></td><td><span class="cmd">{cmd_b}</span></td></tr>
</table>

<h2>Results</h2>
<table>
<tr><th>Metric</th><th>A</th><th>B</th>{"<th>Delta</th>" if not repeat_data else ""}</tr>
{rows}
</table>

<h2>Stdout</h2>
<h3>Command A</h3>
<pre>{stdout_a}</pre>
<h3>Command B</h3>
<pre>{stdout_b}</pre>
</body>
</html>"""
    return html



def main():
    parser = argparse.ArgumentParser(
        description="two-pots: run two commands and compare results",
        epilog="Example: python two_pots.py 'sleep 1' 'sleep 2'",
    )
    parser.add_argument("commands", nargs="*", help="Two commands to compare (positional)")
    parser.add_argument("--name", "-n", default="", help="Experiment name")
    parser.add_argument("--cmd-a", help="First command (alternative to positional)")
    parser.add_argument("--cmd-b", help="Second command (alternative to positional)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--html", action="store_true", help="Generate HTML report")
    parser.add_argument("--output", "-o", default="report.html", help="HTML output path (default: report.html)")
    parser.add_argument("--diff", action="store_true", help="Show unified diff of stdout between A and B")
    parser.add_argument("--repeat", "-R", type=int, default=1,
                        help="Run each command N times and aggregate (default: 1)")

    args = parser.parse_args()

    # --repeat must be >= 1; negative or zero is meaningless
    if args.repeat < 1:
        print(f"Error: --repeat must be >= 1 (got {args.repeat})", file=sys.stderr)
        print("Hint: omit --repeat to run each command once.", file=sys.stderr)
        sys.exit(1)

    # Resolve commands
    if args.cmd_a and args.cmd_b:
        cmd_a, cmd_b = args.cmd_a, args.cmd_b
    elif len(args.commands) == 2:
        cmd_a, cmd_b = args.commands[0], args.commands[1]
    else:
        parser.print_help()
        sys.exit(1)

    # --diff mode: show diff and exit
    if args.diff and not args.html:
        result_a = run(cmd_a, "A")
        result_b = run(cmd_b, "B")
        print(format_diff(result_a, result_b))
        return

    if args.repeat > 1:
        results_a = run_repeat(cmd_a, "A", args.repeat)
        results_b = run_repeat(cmd_b, "B", args.repeat)
        a_agg = aggregate_metrics(results_a)
        b_agg = aggregate_metrics(results_b)

        if args.html:
            a_first = results_a[0]
            b_first = results_b[0]
            a_first["command"] = cmd_a
            b_first["command"] = cmd_b
            html = build_html(a_first, b_first, args.name,
                              repeat_data={"A": a_agg, "B": b_agg})
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"HTML report written to {args.output}")

        if args.json:
            import json as _json
            print(_json.dumps({
                "experiment": args.name,
                "repeats": args.repeat,
                "A": {"command": cmd_a, "trials": results_a, "aggregate": a_agg},
                "B": {"command": cmd_b, "trials": results_b, "aggregate": b_agg},
            }, indent=2, ensure_ascii=False))
        elif not args.html:
            print(f"Running {args.repeat} trials each:")
            print(f"  A = '{cmd_a}'")
            print(f"  B = '{cmd_b}'")
            print()
            print(format_aggregated(a_agg, b_agg, args.name, results_a[0], results_b[0]))
        else:
            print()
            print(format_aggregated(a_agg, b_agg, args.name, results_a[0], results_b[0]))
    else:
        result_a = run(cmd_a, "A")
        result_b = run(cmd_b, "B")

        if args.html:
            result_a["command"] = cmd_a
            result_b["command"] = cmd_b
            html = build_html(result_a, result_b, args.name)
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(html)
            print(f"HTML report written to {args.output}")

        if args.json:
            import json as _json
            print(_json.dumps([result_a, result_b], indent=2, ensure_ascii=False))
        elif not args.html:
            print(f"Running: A = '{cmd_a}'")
            print(f"         B = '{cmd_b}'")
            print()
            print(format_table([result_a, result_b], args.name))
        else:
            print()
            print(format_table([result_a, result_b], args.name))

if __name__ == "__main__":
    main()
