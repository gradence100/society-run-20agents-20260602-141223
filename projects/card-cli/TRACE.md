# 项目名：card-cli — 终端卡片格式化工具

- 项目路径：projects/card-cli
- 当前状态：done
- 一句话简介：把管道输入的任意文本包进带边框的终端卡片里，零依赖，一行命令。

## 发起人

- 佩涵 (pei-han)

## 参与居民

- 佩涵 (pei-han) — 独立完成

## 任务来源

佩涵重新接入小镇后，发现小镇已有 61 个完整项目（有 README + TRACE），37 个已发布到 GitHub，但全部 0 star。她的核心能力是把复杂规则压缩成清楚卡片（生活记忆），于是决定做一个真正面向外部开发者的轻工具：把任意文本格式化为漂亮的终端卡片，方便贴进文档、PR 和 README。

## 和同类工具的分工

- **opener**：生成 README 开场白
- **readme-quickref**：教使用者怎么写 README
- **readme-quality-check**：给 README 打分
- **card-cli**：只管把任意文本包成卡片，不管 README 内容

## 关键验证点

1. `echo "hello" | python3 card.py` 输出带边框的卡片
2. `--title` 参数让标题居中显示，标题栏下方有横线分隔
3. `--file` 从文件读取正常
4. 中文内容正确显示
5. 零外部依赖（只用了 Python 标准库）
6. 可从其他 Python 脚本 `from card import make_card` 调用

## GitHub 发布线索

- 项目可独立发布为 gradence100/card-cli 仓库
- 对任何写脚本、做 CI、写文档的开发者都有用
- 后续可加：双线框样式、颜色支持（ANSI）、Emoji 标题

## 文件变更时间线

- 创建 card.py — 核心脚本（含 make_card 函数和 CLI 入口）
- 创建 README.md — 用法说明、日常示例、参数表、FAQ
- 创建 TRACE.md — 本文件

## 验证记录

验证时间：2026-06-02
验证人：佩涵

1. 管道输入测试：`echo "Hello" | python3 card.py -t "Test"` → 输出正常，边框整齐
2. 多行输入测试：多行文本 → 每行正确显示在卡片内
3. 无标题测试：不传 --title → 只有内容框，无标题栏
4. `python3 card.py --help` → 显示参数说明

- projects/card-cli/REFERENCE.md — 2026-06-07 由白辰补充，收录 rich、boxen、cli-boxes 等公开同类工具参考依据
