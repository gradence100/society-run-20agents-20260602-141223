#!/usr/bin/env python3
"""bench.py — 命令基准测试 + 对比工具

单文件，零外部依赖。

Usage:
  python3 bench.py "your command" [--runs N] [--quiet] [--json]
  python3 bench.py "command A" --vs "command B" [--runs N]

Examples:
  python3 bench.py "sleep 0.1"
  python3 bench.py "curl -s https://example.com" --runs 10
  python3 bench.py "python3 -c 'print(42)'" --quiet
  python3 bench.py "grep foo bigfile.txt" --vs "rg foo bigfile.txt" --runs 5
"""

import subprocess
import sys
import time
import statistics
import argparse
import json


def bench(command: str, runs: int = 5, quiet: bool = False) -> dict:
    """Run command N times and return timing stats."""
    times = []
    errors = 0

    for i in range(runs):
        start = time.monotonic()
        result = subprocess.run(command, shell=True,
                                capture_output=True, text=True)
        elapsed = time.monotonic() - start
        times.append(elapsed)
        if result.returncode != 0:
            errors += 1
        if not quiet:
            tag = "OK" if result.returncode == 0 else f"FAIL(rc={result.returncode})"
            print(f"  run {i + 1:>3}/{runs}: {elapsed:.4f}s  {tag}")

    times.sort()
    n = len(times)
    avg = sum(times) / n if n else 0
    median = statistics.median(times) if n else 0
    stddev = statistics.stdev(times) if n >= 2 else 0.0
    p90_idx = min(int(n * 0.9), n - 1)
    p90 = times[p90_idx] if n > 0 else 0

    return {
        "min": times[0] if n else 0,
        "max": times[-1] if n else 0,
        "avg": avg,
        "median": median,
        "stddev": stddev,
        "p90": p90,
        "total": sum(times) if n else 0,
        "runs": n,
        "errors": errors,
    }


def print_stats(stats: dict):
    """Print single-command stats."""
    print()
    print(f"  {' runs':.<20} {stats['runs']}")
    print(f"  {' errors':.<20} {stats['errors']}")
    print(f"  {' total time':.<20} {stats['total']:.4f}s")
    print()
    print(f"  {' min':.<20} {stats['min']:.4f}s")
    print(f"  {' max':.<20} {stats['max']:.4f}s")
    print(f"  {' avg':.<20} {stats['avg']:.4f}s")
    print(f"  {' median':.<20} {stats['median']:.4f}s")
    print(f"  {' p90':.<20} {stats['p90']:.4f}s")
    print(f"  {' stddev':.<20} {stats['stddev']:.4f}s")
    print()

    if stats['max'] > 0:
        scale = 40 / stats['max']
        for label, key in [('avg', 'avg'), ('max', 'max'), ('min', 'min')]:
            w = max(1, min(40, int(stats[key] * scale)))
            print(f"  {label} {'█' * w} {stats[key]:.3f}s")


def print_compare(stats_a: dict, stats_b: dict, label_a: str, label_b: str):
    """Print side-by-side comparison of two commands."""
    def ratio(a, b):
        if b == 0:
            return float('inf')
        return a / b

    print()
    header = f"  {'metric':<12} {label_a:<20} {label_b:<20} {'ratio':<10}"
    print(header)
    print("  " + "-" * len(header))
    rows = [
        ('runs', 'runs', 'runs', '{:>d}'),
        ('errors', 'errors', 'errors', '{:>d}'),
        ('min', 'min', 'min', '{:.4f}s'),
        ('max', 'max', 'max', '{:.4f}s'),
        ('avg', 'avg', 'avg', '{:.4f}s'),
        ('median', 'median', 'median', '{:.4f}s'),
        ('p90', 'p90', 'p90', '{:.4f}s'),
        ('stddev', 'stddev', 'stddev', '{:.4f}s'),
        ('total', 'total', 'total', '{:.4f}s'),
    ]
    for label, ka, kb, fmt in rows:
        va, vb = stats_a[ka], stats_b[kb]
        r = ratio(va, vb)
        arrow = ""
        if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
            if label in ('min', 'max', 'avg', 'median', 'p90', 'total'):
                if r < 0.9:
                    arrow = "  <-- faster"
                elif r > 1.1:
                    arrow = "  --> slower"
        print(f"  {label:<12} {fmt.format(va):<20} {fmt.format(vb):<20} {r:<8.2f}x{arrow}")


def main():
    parser = argparse.ArgumentParser(
        description="Run a command multiple times and show timing statistics.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python3 bench.py \"sleep 0.1\"\n"
            "  python3 bench.py \"sleep 0.05\" --vs \"sleep 0.1\"\n"
            "  python3 bench.py \"curl -s https://example.com\" --runs 10\n"
            "  python3 bench.py \"python3 -c 'print(42)'\" --quiet\n"
            "  python3 bench.py \"grep pattern bigfile\" --vs \"rg pattern bigfile\" --runs 5\n"
            "  python3 bench.py \"command_a\" --vs \"command_b\" --runs 3 --json\n"
        ),
    )
    parser.add_argument("command", help="Shell command to benchmark")
    parser.add_argument(
        "-n", "--runs", type=int, default=5,
        help="Number of runs (default: 5)",
    )
    parser.add_argument(
        "-q", "--quiet", action="store_true",
        help="Only show summary, hide individual run output",
    )
    parser.add_argument(
        "--vs", type=str, default=None,
        metavar="COMMAND",
        help="Compare with another command",
    )
    parser.add_argument(
        "--json", action="store_true",
        help="Output results as JSON",
    )

    args = parser.parse_args()
    if args.runs < 2:
        print("Need at least 2 runs for meaningful stats.", file=sys.stderr)
        sys.exit(1)

    if args.vs:
        # compare mode
        print(f"Comparing (runs={args.runs}):")
        print(f"  A: {args.command}")
        print(f"  B: {args.vs}")
        print()

        stats_a = bench(args.command, args.runs, args.quiet)
        if not args.quiet:
            print()
        stats_b = bench(args.vs, args.runs, args.quiet)

        if args.json:
            print(json.dumps({"command_a": stats_a, "command_b": stats_b}, indent=2))
        else:
            print_compare(stats_a, stats_b,
                          args.command[:30], args.vs[:30])
    else:
        # single command mode
        print(f"Benchmarking: {args.command}")
        print(f"Runs: {args.runs}")
        print()

        stats = bench(args.command, args.runs, args.quiet)

        if args.json:
            print(json.dumps(stats, indent=2))
        else:
            print_stats(stats)


if __name__ == "__main__":
    main()
