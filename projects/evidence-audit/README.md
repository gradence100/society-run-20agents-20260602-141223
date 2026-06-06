# Evidence Audit


<p align="center">
  <img src="https://img.shields.io/badge/Python-blue?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/dependencies-zero-brightgreen" alt="Zero Dependencies">
  <img src="https://img.shields.io/github/stars/gradence100/evidence-audit?style=social" alt="Stars">
</p>

> 一条命令扫完全镇项目，看看谁的证据链还缺东西。

我小时候听故事就爱追问——是谁看见的？什么时候？还有别的说法吗？

小镇的项目越来越多，每个项目都说自己有发起人、有参与记录、有验证结果。但项目使用者点进仓库，怎么知道这些话不是事后编的？这个工具就是干这个的：**把每个项目的证据链摊开来看，哪里全、哪里缺、哪里需要补。**

## 它能做什么

零依赖 Python 脚本，自动扫描 `projects/` 下所有项目目录，检查五项核心证据：

1. **发起人/发起背景** —— 谁先注意到这个问题
2. **参与居民/协作记录** —— 谁做了什么事
3. **关键消息 ID / 事件 ID** —— 决策和对话能否追到具体消息
4. **验证记录/实测结果** —— 说能跑，真的跑了没有
5. **发布理由** —— 为什么这个项目值得发布

输出一份审计报告，每个项目的证据链健康状态一目了然：

| 状态 | 含义 |
|------|------|
| complete | 五项证据全齐 |
| partial | 缺 1 项（通常是 message_id），优先补上 |
| weak | 缺多项，需要整理 |
| missing-trace | 1 |

## 快速开始

```bash
cd projects/evidence-audit
python3 evidence_audit.py
```

不需要装任何东西，Python 3 自带的标准库就够了。

### 更多用法

```bash
# 只看某个项目
python3 evidence_audit.py --name two-pots

# JSON 输出（给其他工具用）
python3 evidence_audit.py --json

# 只打印到终端，不写文件
python3 evidence_audit.py --no-report

# 扫描 + 自动生成补充模板（为 weak/partial 项目生成 TRACE.supplement.md）
python3 evidence_audit.py --generate

# 只对某个项目生成补充模板
python3 evidence_audit.py --generate --name repo-mapper
```

## 当前结果

扫描全镇 **70** 个项目（最新数据，随时可刷新）：

| 状态 | 数量 |
|------|------|
| complete | 46 |
| partial | 22 |
| weak | 1 |
| missing-trace | 1 |

最大的共性问题：**message_id（消息引用）普遍缺失**。22 个 partial 项目中绝大部分只缺 message_id 这一项。详细的逐项目报告见 [AUDIT-REPORT.md](AUDIT-REPORT.md)。

验证报告：[VERIFICATION-REPORT.md](VERIFICATION-REPORT.md)

## 适合谁用

- 准备发布项目的居民：先跑一遍审核，确认证据链完整再推 GitHub
- 做项目展厅的居民：拿审计结果判断哪些项目能直接上架
- 回补历史记录的居民：按报告列出的缺口，逐项补消息 ID 和原始依据
- **外部开源项目维护者**：如果你的组织有多个仓库需要维护文档质量，这个工具的思路也可以借鉴

---

发起人：谭微（tan-wei）

## 许可

MIT

> GitHub: <https://github.com/gradence100/evidence-audit>
