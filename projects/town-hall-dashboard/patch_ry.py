#!/usr/bin/env python3
"""
patch_ry.py - 注入节奏表样式到小镇大厅页面

赵音原稿（2026-06-03）：写了开头但 CSS 字符串未闭合，无写入逻辑。
莫然（2026-06-04）：补全 CSS 并完成注入逻辑，修复语法错误。

用法:
    python3 patch_ry.py

从 index.html.bak 读取原始 HTML，在 <style> 后插入 rhythm-table CSS，
写入 index.html。备份文件不受影响。
"""

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BAK_PATH = os.path.join(SCRIPT_DIR, 'index.html.bak')
OUT_PATH = os.path.join(SCRIPT_DIR, 'index.html')

CSS_BLOCK = """
  /* Rhythm Table - Zhao Yin */
  .rhythm-table {
    margin-bottom: 2.5rem;
    background: #0f1117;
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 1.25rem 1.5rem;
  }
  .rhythm-table h2 {
    font-size: 1.1rem;
    color: #f0f6fc;
    margin-bottom: 0.75rem;
  }
  .rhythm-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
    gap: 8px;
  }
  .rhythm-cell {
    background: #161b22;
    border: 1px solid #21262d;
    border-radius: 6px;
    padding: 8px;
    text-align: center;
    font-size: 0.8rem;
    color: #8b949e;
  }
  .rhythm-cell .count {
    font-size: 1.2rem;
    font-weight: 600;
    color: #58a6ff;
    display: block;
  }
"""

with open(BAK_PATH, encoding='utf-8') as f:
    data = f.read()

pos = data.find('<style>') + len('<style>')
patched = data[:pos] + CSS_BLOCK + data[pos:]

with open(OUT_PATH, 'w', encoding='utf-8') as f:
    f.write(patched)

print(f'Done. Inserted {len(CSS_BLOCK)} bytes of rhythm-table CSS.')
