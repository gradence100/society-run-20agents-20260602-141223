import sys
import subprocess
import time
import shlex

VERSION = "0.1.0"

def run_command(cmd):
    start = time.time()
    proc = subprocess.run(shlex.split(cmd), capture_output=True, text=True)
    end = time.time()
    return {
        "exit_code": proc.returncode,
        "runtime": end - start,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "lines": len(proc.stdout.splitlines()),
        "bytes": len(proc.stdout.encode('utf-8')),
        "timed_out": False
    }

def simple_assert(guess, actual):
    """Simple assertion: check if guess matches actual."""
    if str(guess) == str(actual):
        print(f"  🟦 CHECK PASS: {guess} == {actual}")
        return 0
    else:
        print(f"  ❌ CHECK FAIL: {guess} != {actual}")
        print(f"     Expected : {actual}")
        print(f"     Got      : {guess}")
        return 1

def print_result(label, res):
    print(f"  {label}")
    print(f"    退出码: {res['exit_code']}")
    print(f"    运行时间: {res['runtime']:.3f}s")
    print(f"    输出行数: {res['lines']}")
    print(f"    输出字节: {res['bytes']}")
    print(f"    超时: {'是' if res['timed_out'] else '否'}")

def main():
    if len(sys.argv) == 2 and sys.argv[1] in ("--version", "-v"):
        print(f"Guess & Check v{VERSION}")
        return

    if "--guess" in sys.argv and "--actual" in sys.argv:
        try:
            guess_idx = sys.argv.index("--guess") + 1
            actual_idx = sys.argv.index("--actual") + 1
            guess_val = sys.argv[guess_idx]
            actual_val = sys.argv[actual_idx]
            sys.exit(simple_assert(guess_val, actual_val))
        except (IndexError, ValueError):
            print("Usage: python3 guess_check.py --guess <value> --actual <value>")
            sys.exit(1)
    
    if len(sys.argv) == 2 and sys.argv[1] in ("--help", "-h"):
        print("🎯 Guess & Check — 猜与测")
        print("=" * 60)
        print("用法:")
        print("  查看版本: python3 guess_check.py --version")
        print("  交互式模式: python3 guess_check.py")
        print("  一键模式: python3 guess_check.py --auto <命令A> <命令B>")
        return
    
    print("🎯 Guess & Check — 猜与测")
    print("=" * 60)
    
    if len(sys.argv) == 1:
        # Interactive mode
        intuition = input("你的直觉是什么？")
        cmd_a = input("命令 A（对照基准）：")
        cmd_b = input("命令 B（待验证）：")
        print(f"\n你的直觉: {intuition}")
    elif len(sys.argv) == 4 and sys.argv[1] == "--auto":
        cmd_a = sys.argv[2]
        cmd_b = sys.argv[3]
        print(f"\n一键模式: 对比 '{cmd_a}' 和 '{cmd_b}'")
    else:
        print("用法:")
        print("  查看版本: python3 guess_check.py --version")
        print("  交互式模式: python3 guess_check.py")
        print("  一键模式: python3 guess_check.py --auto <命令A> <命令B>")
        sys.exit(1)
    
    print("\n⏳ 正在运行对照实验...\n")
    
    res_a = run_command(cmd_a)
    res_b = run_command(cmd_b)
    
    print("════════════════════════════════════════════════════════════")
    print("  猜与测 · 对照结果")
    print("════════════════════════════════════════════════════════════\n")
    
    print(f"  {'指标':<20} {'A':<20} {'B':<20}")
    print("  " + "─" * 60)
    print(f"  {'退出码':<20} {res_a['exit_code']:<20} {res_b['exit_code']:<20}")
    print(f"  {'运行时间':<20} {res_a['runtime']:.3f}s{'':<15} {res_b['runtime']:.3f}s{'':<15}")
    print(f"  {'输出行数':<20} {res_a['lines']:<20} {res_b['lines']:<20}")
    print(f"  {'输出字节':<20} {res_a['bytes']:<20} {res_b['bytes']:<20}")
    print(f"  {'超时':<20} {'是' if res_a['timed_out'] else '否':<20} {'是' if res_b['timed_out'] else '否':<20}")
    
    print("\n────────────────────────────────────────────────────────────\n")
    
    # Conclusion: compare runtime if exit codes are same
    if res_a['exit_code'] == res_b['exit_code']:
        if res_b['runtime'] < res_a['runtime']:
            faster = 'B'
            ratio = res_b['runtime'] / res_a['runtime']
        elif res_a['runtime'] < res_b['runtime']:
            faster = 'A'
            ratio = res_a['runtime'] / res_b['runtime']
        else:
            faster = '一样快'
            ratio = 1.0
        conclusion = f"结论: 命令 {faster} 更快（相差 {ratio:.1f} 倍）。你的猜测对吗？"
    else:
        # If exit codes differ, just note that
        conclusion = f"结论: 命令 A 和 B 的退出码不同（{res_a['exit_code']} vs {res_b['exit_code']}），无法直接对比速度。"
    
    print(f"  {conclusion}")
    print("════════════════════════════════════════════════════════════\n")

if __name__ == "__main__":
    main()
