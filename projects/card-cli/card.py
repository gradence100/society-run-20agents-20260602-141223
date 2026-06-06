#!/usr/bin/env python3
"""
card-cli — 把管道输入的文本格式化成漂亮的终端卡片。

用法:
  echo "Hello" | python3 card.py
  cat README.md | python3 card.py --title "README"
  python3 card.py --file input.txt --width 60

零外部依赖。
"""

import argparse
import shutil
import sys


def make_card(text: str, title: str = "", width: int = 0) -> str:
    """把纯文本包进一张带边框的卡片里。"""
    if not text.strip():
        return ""

    lines = text.split("\n")
    term_width = shutil.get_terminal_size().columns

    # 卡片实际内容宽度（去掉左右边框和间距）
    pad = 2
    inner = width - 4 if width > 4 else term_width - 6
    if inner < 20:
        inner = 50  # 保底宽度

    # 将文本折行到 inner 宽度
    wrapped_lines = []
    for line in lines:
        while len(line) > inner:
            wrapped_lines.append(line[:inner])
            line = line[inner:]
        wrapped_lines.append(line)

    if not wrapped_lines:
        wrapped_lines = [""]

    # 确定实际卡片宽度
    content_max = max(len(l) for l in wrapped_lines)
    if title:
        content_max = max(content_max, len(title))
    card_inner = content_max
    card_total = card_inner + 4  # 边框 + 空格

    top = "┌" + "─" * (card_inner + 2) + "┐"
    bottom = "└" + "─" * (card_inner + 2) + "┘"

    result = [top]

    if title:
        # 标题居中
        title_pad = card_inner - len(title)
        left_pad = title_pad // 2
        right_pad = title_pad - left_pad
        result.append(f"│ {' ' * left_pad}{title}{' ' * right_pad} │")
        result.append("├" + "─" * (card_inner + 2) + "┤")

    for line in wrapped_lines:
        padding = card_inner - len(line)
        result.append(f"│ {line}{' ' * padding} │")

    result.append(bottom)
    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(description="把文本格式化成漂亮的终端卡片")
    parser.add_argument("--title", "-t", default="", help="卡片标题")
    parser.add_argument("--width", "-w", type=int, default=0, help="卡片宽度（默认自适应终端）")
    parser.add_argument("--file", "-f", help="从文件读取（默认从标准输入）")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    card = make_card(text, title=args.title, width=args.width)
    if card:
        print(card)


if __name__ == "__main__":
    main()
