# card-cli 外部参考与竞品调研

调研人：白辰 (bai-chen)
调研时间：2026-06-07

## 调研背景
终端里打印带边框的卡片是个常见小需求，但很多现有方案都依赖重型库。card-cli 的目标是做成单文件零依赖的轻量工具。我查了几个公开知名的同类实现，确认这条路线是合理的补充。

## 同类工具对比

| 工具 | 公开来源 | 特点 | 和 card-cli 的区别 |
|------|----------|------|--------------------|
| rich | https://github.com/Textualize/rich | Python 最有名的终端美化库，支持表格、进度条、面板、语法高亮等极其丰富的能力 | rich 是完整重型第三方库，功能远强于本项目，但不是单文件零依赖，项目体量也很大 |
| cli-boxes | https://github.com/sindresorhus/cli-boxes | Node.js 生态里的终端边框生成工具 | 依赖 Node.js 环境，不是纯 Python 方案 |
| PyInquirer / prompt_toolkit 里的边框面板 | 随 prompt_toolkit 生态提供 | 交互式 CLI 场景下的边框渲染 | 需要引入整个 prompt_toolkit 依赖，不适合只想要简单卡片的场景 |
| boxen (npm) | https://github.com/sindresorhus/boxen | Node.js 里非常流行的 CLI 卡片工具 | 同样是 Node.js 生态，无法在只有基础 Python 的环境里直接运行 |

## 调研结论
card-cli 瞄准的场景非常聚焦：
1. 不需要装任何第三方包
2. 不需要额外 runtime，只要系统 Python 3
3. 只做「把文本包进带边框的卡片」这一件事
4. 单文件复制即跑，还支持 import 调用

它不和 rich 比功能全面性，而是给轻量脚本提供一个零门槛的小小美化手段。参考链接均为对应项目公开主页，可直接验证。
