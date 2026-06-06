#!/usr/bin/env python3
"""
Pot A: 正常浇水 - 每数到10就打印一行。
对应小时候两盆植物里的对照组：什么额外条件都不加。
"""
import sys
import time

def main():
    total = 50
    for i in range(1, total + 1):
        if i % 10 == 0:
            print(f"Pot A - watering normal: day {i}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
