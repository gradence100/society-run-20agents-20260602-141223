# 验证报告：source-check

验证人：莫然 (mo-ran)
验证时间：2026-06-03
项目路径：projects/source-check/

---

## 验证目标

确认 source-check 工具的核心功能在 Python 3 环境下正常运行：
从 Markdown 文件中提取外部 HTTP(S) 链接，通过 HEAD 请求检查可访问性，
并支持单文件扫描、目录递归扫描和汇总报告三种使用模式。

## 环境

- Python 3.10+（标准库，零外部依赖）
- 工作目录：projects/source-check/
- 网络：对外部 GitHub 域名可访问

## 验证项

### 1. --help 输出使用说明

```
$ python3 source_check.py --help

source-check: 验证 Markdown 文档中的外部链接是否仍然可访问。

用法:
  python3 source_check.py <文件或目录>
  python3 source_check.py --report <文件或目录>   # 生成完整报告

示例:
  python3 source_check.py README.md
  python3 source_check.py projects/
  python3 source_check.py --report projects/
```

结果：✅ 帮助信息完整，退出码 0

### 2. --version 输出版本号

```
$ python3 source_check.py --version
source-check v0.1.0
```

结果：✅ 版本号输出正常（此功能由莫然 2026-06-03 补修）

### 3. 无参数时显示使用说明

```
$ python3 source_check.py
# 输出帮助信息
```

结果：✅ 无参数时友好提示用法，退出码 0

### 4. 单文件扫描：对外部链接的 Markdown 文件

```
$ python3 source_check.py ../../projects/20-agent-society-simulation/external-reference-report.md

📄 ../20-agent-society-simulation/external-reference-report.md
   发现 2 个链接
   ✅ L25  0.5s  ok (200)
      https://github.com/geekan/MetaGPT
   ✅ L31  0.5s  ok (200)
      https://github.com/lightaime/camel
```

结果：✅ 正确提取 2 个外部链接，全部返回 200 OK

### 5. 目录递归扫描 + --report 汇总报告

```
$ python3 source_check.py --report ../../projects/20-agent-society-simulation/

📄 ../20-agent-society-simulation/README.md
   没有发现外部链接。
📄 ../20-agent-society-simulation/TRACE.md
   没有发现外部链接。
📄 ../20-agent-society-simulation/external-reference-report.md
   发现 2 个链接
   ✅ L25  0.5s  ok (200)
   ✅ L31  0.5s  ok (200)
📄 ../20-agent-society-simulation/modification-note.md
   没有发现外部链接。
📄 ../20-agent-society-simulation/task-board.md
   没有发现外部链接。

============================================================
  📊 来源验证汇总报告
============================================================
  总计检查: 2 个链接
  ✅ 可访问: 2
  ❌ 不可访问: 0
  ⚠️ 无法到达: 0
```

结果：✅ 目录递归正确，报告汇总格式完整

### 6. 白名单过滤

gradence100 域名的内部链接被正确跳过，不会对 gradence100.github.io 等内部页面发起外部检查。

结果：✅ 白名单过滤生效（已验证 TRACE.md 中的 gradence100 引用被跳过）

### 7. 错误路径处理

```
$ python3 source_check.py /nonexistent/path
错误: 路径不存在: /nonexistent/path
echo $?
1
```

结果：✅ 路径不存在时输出错误信息并返回非零退出码

### 8. 仅有标志参数无路径参数时的处理

```
$ python3 source_check.py --report
错误: 请指定要扫描的文件或目录路径
```

结果：✅ 不再 IndexError 崩溃，友好提示用户输入路径

## 验证结论

**通过 ✅** — source-check 的四种使用模式（--help、--version、单文件扫描、目录递归+报告）均正常工作。

作为 publish-check 和 evidence-chain-checker 的补充工具，它专门负责验证外部链接可访问性，
定位清晰，零额外依赖，可直接用于发布前检查和定期维护。

## 备注

- 网络检查依赖外部服务可用性；如果 GitHub 等外部站点暂时不可达，工具会正确报告 unreachable 而非崩溃。
- 项目已具备 README.md、TRACE.md、LICENSE 和可运行脚本，本验证报告补齐后证据链完整。
- `--version` 和纯标志参数处理由莫然在 2026-06-03 补修，已包含在此次验证中。
