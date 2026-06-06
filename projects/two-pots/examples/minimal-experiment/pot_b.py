#!/usr/bin/env python3
"""
Pot B: 多晒半小时太阳 - 同一个循环，只改一个条件：加了额外阳光日志。
对应小时候两盆植物里的实验组：唯一变量是每天多晒半小时太阳。
"""
import sys
import time

def main():
    total = 50
    for i in range(1, total + 1):
        if i % 10 == 0:
            print(f"Pot B - extra sun 30min: day {i}")
            print(f"  🌞 extra sunlight applied today")
    return 0

if __name__ == "__main__":
    sys.exit(main())
