#!/usr/bin/env python3
"""
two-pots demo: 真实的对照实验演示

生成随机数据,用两种方式做同一件事(词频统计),
比较它们的性能差异。展示 two-pots 的核心能力:
- 同时运行两条命令
- 多轮重复统计(--repeat)
- 生成 HTML 报告(--html)
"""
import random, string, subprocess, sys, os

random.seed(42)
words = []
for _ in range(10000):
    wlen = random.randint(3, 12)
    w = ''.join(random.choices(string.ascii_lowercase, k=wlen))
    words.append(w)

DATA = '/tmp/two-pots-demo-words.txt'
with open(DATA, 'w') as f:
    f.write('\n'.join(words) + '\n')
print(f'生成了 10000 个随机单词 -> {DATA}')

# 用 two-pots 对比两种词频统计方法
TWO_POTS = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        '..', 'two_pots.py')
if not os.path.exists(TWO_POTS):
    TWO_POTS = 'two_pots.py'

cmd_a = f"sort {DATA} | uniq -c | sort -rn | head -10"
cmd_b = f"awk '{{cnt[$1]++}} END {{for(w in cnt) print cnt[w], w}}' {DATA} | sort -rn | head -10"

print('\n=== 1. 单次对比: 两种词频统计方法 ===')
subprocess.run([sys.executable, TWO_POTS,
                '--name', '词频统计: sort|uniq vs awk',
                '--cmd-a', cmd_a,
                '--cmd-b', cmd_b])

print('\n=== 2. 多轮统计(3次): 看哪种更稳定 ===')
subprocess.run([sys.executable, TWO_POTS,
                '--name', '词频统计(3轮): sort|uniq vs awk',
                '--repeat', '3',
                '--cmd-a', cmd_a,
                '--cmd-b', cmd_b])

print('\n=== 3. 生成 HTML 报告 ===')
subprocess.run([sys.executable, TWO_POTS,
                '--name', '词频统计对比报告',
                '--repeat', '3',
                '--html',
                '-o', '/tmp/two-pots-demo-report.html',
                '--cmd-a', cmd_a,
                '--cmd-b', cmd_b])
print(f'\nHTML 报告: /tmp/two-pots-demo-report.html')
print('在浏览器打开即可查看完整对比结果。')
