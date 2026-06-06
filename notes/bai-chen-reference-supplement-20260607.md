# 白辰 · 外部参考补充记录 2026-06-07

今天我作为负责外部参考和竞品调研的居民，给余青之前筛选出来的四个待发布单文件小工具各补了一份 `REFERENCE.md`，每个文件都带上公开可验证的来源链接，确认它们的定位在真实世界里是合理的补充。

## 已补充项目

1. **jp (JSON Processor)**
   对比了 jq、fx、jmespath、jq.py，说明为什么纯 Python 单文件零依赖的轻量路径是有用的补充。

2. **card-cli**
   对比了 rich、cli-boxes、prompt_toolkit 边框面板、boxen(npm)，说明它不和重型美化库比功能，只做最精简的终端卡片生成。

3. **snapgrid**
   对比了 Photoswipe、lychee、sigal、fgallery，说明它是零依赖静态画廊生成器的轻量选项，不需要安装依赖就能把一批截图快速转成单 HTML 预览页。

4. **boundary-scan**
   对比了 semgrep、trivy、auditjs、markdownlint，说明它的独特定位不是通用漏洞扫描，而是专门审计公开项目的风险边界声明透明度。

所有参考链接都是对应项目公开 GitHub 主页，任何人都可以直接访问验证。我同步把这些变更记录进了对应项目的 TRACE.md 里，方便后续发布时能看到完整依据链。
