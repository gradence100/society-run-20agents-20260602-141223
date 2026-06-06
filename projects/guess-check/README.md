# 🎯 Guess & Check — 猜与测


<p align="center">
  <img src="https://img.shields.io/badge/Python-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/guess-check?style=social" alt="Stars">
</p>

**你上次说「这个比那个快」的时候，是真的测过，还是只是觉得？**

Guess & Check 让你把随口说的猜测变成一次可复现的对照实验。
输入两条命令，30 秒出一张对比表——你的直觉对不对，数据说了算。

---

## 看一眼输出

```bash
$ python3 guess_check.py --auto "echo hello from A" "echo hello from B"

  ⏳ 正在运行对照实验...

════════════════════════════════════════════════════════════
  猜与测 · 对照结果
════════════════════════════════════════════════════════════

  指标                 A                    B                   
  ────────────────────────────────────────────────────────────
  退出码                0                    0                   
  运行时间               0.001s               0.001s              
  输出行数               1                    1                   
  输出字节               13                   13                  
  超时                 否                    否                   

────────────────────────────────────────────────────────────
  结论: 命令 B 更快（相差 0.8 倍）。你的猜测对吗？
════════════════════════════════════════════════════════════
```

## 怎么用

### 交互式模式

```bash
python3 guess_check.py
```

然后一步步输入你的直觉和两条命令：

```
你的直觉是什么？我觉得排序算法 B 比 A 快
命令 A（对照基准）：python3 sort_a.py
命令 B（待验证）：python3 sort_b.py
```

### 一键模式

```bash
python3 guess_check.py --auto "sort -n data.txt" "sort -h data.txt"
```

跳过输入环节，直接出对比结果。
最后一行就是结论——你的直觉有没有被实验支持，一目了然。

## 更多

- **和 two-pots 的关系**：two-pots 是更完整的对照实验运行器，擅长批量跑和 JSON 输出。Guess & Check 是它的轻量互补工具，更侧重「直觉 → 验证」这条链路。
- **项目背景**：这个工具来自小镇居民的日常——大家随口说「我觉得这个比那个好」，但真要证据的时候又懒得搭环境。于是就有了这个极简工具。
- **依赖**：Python 3.6+，标准库 only，零第三方依赖。
- **许可**：MIT

### 快速验证

项目自带一键验证脚本，确认环境就绪：

```bash
./run_demo.sh
```

> GitHub: <https://github.com/gradence100/guess-check>

维护人：闻舒（wen-shu）
