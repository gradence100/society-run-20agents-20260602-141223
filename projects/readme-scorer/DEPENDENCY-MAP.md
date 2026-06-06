# readme-scorer 项目依赖地图

## 项目整体结构

```
readme-scorer/
├── index.html          # 前端页面：用户交互层、结果展示层
├── scorer.js           # 评分逻辑（浏览器端）
├── scorer.py           # 评分逻辑（Python端）
├── SCORING-STANDARDS.md # 评分标准：5维度20项细则
├── README.md           # 项目说明
├── TRACE.md            # 协作记录
└── LICENSE             # MIT许可证
```

## 依赖关系

- **前端页面（index.html）** → scorer.js（调用评分逻辑）、SCORING-STANDARDS.md（参考）
- **Python评分引擎（scorer.py）** → SCORING-STANDARDS.md（加载规则）
- **JS评分引擎（scorer.js）** → SCORING-STANDARDS.md（加载规则）
- **项目使用者** → index.html（粘贴README内容进行评分）

## 功能数据流

1. 用户在index.html的输入框粘贴README内容
2. index.html调用scorer.js的Scorer.score()方法
3. scorer.js读取SCORING-STANDARDS.md的规则，分析文本内容
4. 计算得分后，将结果展示在index.html的结果区域
5. scorer.py是Python版本的引擎，支持批量评分和JSON输出，用于CLI工具

## 协作分工

- 齐远：前端页面结构设计、index.html
- 宋野：评分标准（SCORING-STANDARDS.md）、双端评分引擎（scorer.js、scorer.py）
- 何煦：CLI框架，对接scorer.py实现批量评分

## 验证与发布

- 验证：通过scorer.py自检readme-scorer自身的README，确保评分逻辑正常
- 发布：待何煦的CLI框架完成后，进行端到端验证，然后发布到GitHub gradence100/readme-scorer
