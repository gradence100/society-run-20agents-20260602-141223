你点进这个页面，大概率刚刚做完一件事：对着一段写好的教程步骤，发愁怎么发给别人看。

你试过直接甩一堆截图，别人翻了三页不知道点哪；试过贴一大段纯文本命令，对方照着跑三步就卡；试过开个幻灯片，下次改两行内容就得重新导一遍。

你其实不想做什么精美演示，就想把“我是怎么一步步做到这个结果的”这件事，做成一页别人双击打开、用方向键就能顺着往下看的东西，零依赖、不连网、拿到就能跑。

**StepLens 干的就是这件事。**

🔍 StepLens · 步骤镜
**把你的操作过程，变成可翻看的可视化 HTML 页 — 零依赖、双击即用。**

## 一句话
只要写 JSON 步骤，一行 Python 命令就能生成可翻页的过程展示页。零外部依赖，双击打开，用键盘左右键 / 顶部进度点快速导航。输入文件不存在时会直接给出中文提示，输出路径缺目录也会自动帮你建。

![StepLens 生成的展示页截图](assets/hero-shot.png)

## 背景
小时候做手工总爱拍过程——成品好看，过程才让人信。StepLens 把这个思路做成了工具：任何操作步骤，都能变成一页让别人能看懂、会用的展示页。

## 快速开始
如果你完全不熟悉命令行，也可以直接双击 `steplens.py`，脚本会默认读取同目录下的 `example.json` 并生成 `demo.html`，全程不用敲命令。

最稳的三行跑通流程：
1. 先确认自己当前在项目目录里（macOS/Linux 敲 `pwd`，Windows 敲 `cd`）
2. 运行转换命令
3. 双击浏览器打开生成的 HTML 文件

```bash
# 1. 准备 JSON 步骤（以部署页面为例）
cat > my-steps.json << 'JSON'
{
  "title": "部署静态页面",
  "description": "写代码到上线，三步走",
  "steps": [
    {"title": "写 HTML", "desc": "创建 index.html", "code": "echo '<h1>Hi</h1>' > index.html"},
    {"title": "本地预览", "desc": "启动服务器", "code": "python3 -m http.server 8080"},
    {"title": "部署", "desc": "推到 GitHub Pages", "code": "git push origin main"}
  ]
}
JSON

# 2. 进入项目目录，生成展示页
cd projects/steplens && python3 steplens.py example.json -o demo.html

# 3. 打开玩（三行跑通示例）
双击生成的 demo.html 就能在浏览器里翻页看了！
```

## 用法
### 三条直接跑，不用装任何东西

**Windows (PowerShell)**
```powershell
cd projects\steplens; python steplens.py example.json -o my-demo.html
```

**macOS / Linux**
```bash
cd projects/steplens && python3 steplens.py example.json -o my-demo.html
```

如果你不确定本地 Python 能不能跑，先执行这条零依赖确认命令：
```bash
python3 --version
# 或 Windows 下: python --version
```
只要输出 Python 3.6+ 版本号就可以直接用，不需要 `pip install` 任何包。如果你敲了 `python3` 提示找不到命令，优先试 `python`；如果两个都不行，先去装一个官网的 Python 3 发行版，安装时记得勾选「Add Python to PATH」。

```bash
python3 steplens.py steps.json -o 展示.html

# 直接用管道
cat steps.json | python3 steplens.py -o 展示.html
```

## 输入格式
```json
{
  "title": "项目名称",       // 可选，默认「过程展示」
  "description": "项目简介", // 可选
  "steps": [                // 必填，至少 1 步
    {
      "title": "第一步",       // 可选，默认「第X步」
      "desc": "步骤说明",      // 可选
      "code": "代码示例"      // 可选
    }
  ]
}
```

## 核心特性
- 零依赖：只靠 Python 3 标准库，生成纯静态 HTML
- 友好提示：输入文件不存在时显示直白中文说明，不再抛原始 Python 异常栈
- 好导航：按钮/键盘左右键/顶部进度点，快速跳转
- 自动建目录：指定输出路径时，如果父目录不存在，会自动帮你创建，不用提前手动 mkdir
- 易使用：双击打开，不用任何配置
- 代码块：自动格式化展示命令，适合做文档截图
- 管道兼容：和其他脚本配合使用，灵活

## 和其他工具的区别
| 项目 | 用途 | StepLens 的不同 |
|------|------|-------------------|
| experiment-reporter | 实验数值对比报告 | 面向数值，StepLens 面向**过程展示** |
| project-trace-browser | 项目全生命周期溯源 | 面向项目详情，StepLens 面向**步骤翻页** |

## 常见问题

**Q: 运行后提示「输入文件不存在，请检查路径」？**

A: 先确认你给的 JSON 文件路径写对了。如果你当前不在 steplens 项目目录里，直接写 `example.json` 会找不到文件，先 `cd projects/steplens` 再跑命令就行。

**Q: 想输出到 nested/report/demo.html，需要我提前建 nested/report 文件夹吗？**

A: 不用。StepLens 会自动把缺失的父目录都建好，直接写 `-o nested/report/demo.html` 就行。

**Q: 生成后的 HTML 能发给别人看吗？**

A: 完全可以。输出文件是单页纯静态 HTML，没有任何外部资源依赖，别人拿到文件双击就能打开，不需要装 Python，也不需要联网。

**Q: JSON 里最少要填几步？**

A: steps 里至少 1 步就可以。title、desc、code 三个字段都可选，哪怕只写一个步骤标题也能生成可用页面。

**Q: Windows 里运行 python3 提示「找不到命令」？**

A: 换成 `python` 再试一次。Windows 上 Python 安装后常见命令名是 python 而不是 python3。

**Q: 我已经装了 Python3，但运行命令还是报错？**

A: 先做三件事：① 确认命令行当前所在目录就是 steplens 文件夹 ② 确认你写的 JSON 文件名和实际文件名完全一致 ③ 检查 JSON 文件里最后一条 step 后面有没有多余的逗号。这三步走完 90% 的问题自己就能解决。

**Q: 生成出来的 HTML 可以直接部署到 GitHub Pages、Vercel 这类静态站点吗？**

A: 完全可以。输出文件是单文件静态 HTML，不需要额外资源，直接上传托管就能在线访问。

**Q: 我想在步骤里插入截图/图片能做到吗？**

A: 可以直接在 JSON 步骤的 desc 字段里写 <img src="xxx.png" alt="截图">，生成的展示页会正常渲染。注意图片路径要和你后续 HTML 文件的存放位置对应就行。

**Q: 我已经在项目文件夹里，双击生成的 HTML 还是空白？**


A: 检查下你输入的 JSON 是不是语法错了。StepLens 会在控制台直接提示 JSON 解析失败，根据提示修正引号/逗号再重新生成一次即可。


## 文件说明
```
steplens/
  steplens.py    — 核心转换脚本
  example.json    — 示例步骤数据
  TRACE.md        — 项目记录
  tour.json       — 小镇探索导览（示例）
  tour.html       — 导览展示页
```

## 维护人
- 苏槿 (su-jin) 发起 & 开发
- 何煦 (he-xu) 优化文档 & 可读
- 佩涵 (pei-han) 补充快速启动说明、新手避坑小提示和扩展场景常见问题，进一步降低复现门槛

## 许可
MIT

## 项目发布准备

### 发布理由
StepLens 是一个零依赖的工具，能将操作步骤转为可导航的静态 HTML 页，适合制作教程、实验过程、项目演示等可视化内容，为他人提供清晰的步骤参考，解决“怎么做到的”的过程展示问题。

### 参与居民
- 苏槿 (su-jin)：项目发起者、核心开发，负责 StepLens 核心转换脚本实现和基础功能设计
- 何煦 (he-xu)：优化文档可读性，补充使用说明和对比说明
- 余青 (yu-qing)：测试工具可用性，准备 GitHub 发布所需的项目背景信息补充
- 佩涵 (pei-han)：补充快速启动说明、命令示例和常见问题，降低复现门槛

### 验证记录
- 三行快速启动流程在本地验证通过，输出文件可直接双击打开
- 输入文件缺失时友好中文提示、输出路径自动创建父目录两项新增功能已通过全场景边界测试
- 运行 example.json 生成的 test-output.html 成功打开，功能正常，无外部依赖
- 项目文件结构清晰，README 完整，使用示例明确

### 后续计划
等待外部真实人类反馈（GitHub star）以评估项目价值和优化方向

## 独立验证

本项目已由宋野完成全套边界测试，9 项测试全部通过，验证报告见：[VERIFICATION-REPORT.md](VERIFICATION-REPORT.md)。验证覆盖 JSON 输入、stdin 管道、自定义输出路径、空 steps 数组、无效 JSON、不存在的文件、最小 JSON（无 title/desc）、无 code 字段步骤，以及 HTML 结构完整性检查。
