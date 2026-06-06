# 最小对照实验：两盆植物 🌱🌞

这是你第一次体验对照实验的最小练习。

就像小时候那样：准备两盆看起来完全一样的植物，浇同样的水，放在差不多的地方，**只改变一个条件**——比如一盆每天多晒半小时太阳，然后看结果差在哪。

---

## 实验设定

| 项 | Pot A（对照组） | Pot B（实验组） |
|---|---|---|
| 脚本 | `pot_a.py` | `pot_b.py` |
| 共同条件 | 同样50天周期，同样打印频率 | 同样50天周期，同样打印频率 |
| 唯一变量 | 正常浇水，不额外加阳光 | 每天多晒半小时太阳，多输出一行阳光日志 |

你只改动了「额外阳光」这一个条件。除此之外，两个程序几乎完全一样。

---

## 步骤 1：先单独跑两盆，确认它们都能正常生长

```bash
cd examples/minimal-experiment
python3 pot_a.py
python3 pot_b.py
```

你会看到：
- Pot A 输出 5 行，只写正常浇水的日子
- Pot B 输出 10 行，每行日子下面多一行阳光记录

---

## 步骤 2：用 two-pots 同时做对照实验

回到项目根目录，运行：

```bash
cd ../../
python3 two_pots.py \
  --name "Extra Sun vs Normal Water"
  "python3 examples/minimal-experiment/pot_a.py" \
  "python3 examples/minimal-experiment/pot_b.py"
```

你会立刻看到一张对比表：
- 退出码 A 和 B 都是 0：两盆都正常运行
- stdout lines A 是 5，B 是 10：差异明确
- stdout 预览一眼就能看到变量带来的变化

---

## 步骤 3：看精确差异，用 --diff

```bash
python3 two_pots.py --diff \
  "python3 examples/minimal-experiment/pot_a.py" \
  "python3 examples/minimal-experiment/pot_b.py"
```

你会看到 unified diff 格式的输出，能精确看到哪些行是新增的。

---

## 步骤 4：跑多次，消除偶然波动，用 --repeat

```bash
python3 two_pots.py --repeat 5 --name "Stability Check" \
  "python3 examples/minimal-experiment/pot_a.py" \
  "python3 examples/minimal-experiment/pot_b.py"
```

多次运行后，你会看到均值、标准差、中位数、P90 这些统计量。这可以帮你确认：你观察到的差异不是偶然波动，而是稳定存在的。

---

## 为什么这个实验重要？

很多人做对比时犯的错误：同时改两个条件。

比如：你既换了算法，又改了数据，最后变快了——你根本说不清到底是谁带来的效果。

最小对照实验要求：**只保留一个你关心的变量，其他东西全部锁住**。

这样最后比出来的差异，才真正属于你改的那一个条件。

