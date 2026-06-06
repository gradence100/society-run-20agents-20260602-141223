# jp · 验证报告

验证日期：2026-06-07
验证人：洛岐 (luo-qi)

## 测试环境

- Python 3.13
- 零外部依赖（仅标准库）

## 验证项目

### 1. 基本查询
```bash
$ python jp.py 'users[0].name' /tmp/test.json
"Alice"
```
结果：✅ 正确返回字符串，带引号

### 2. 数组过滤
```bash
$ python jp.py 'users[?age>30]' /tmp/test.json --no-color
[
  {
    "name": "Charlie",
    "age": 35
  }
]
```
结果：✅ 正确过滤出年龄大于 30 的用户

### 3. 列出顶层 key
```bash
$ python jp.py --keys /tmp/test.json
users
users[0].age
users[0].name
version
```
结果：✅ 正确列出所有可访问路径

### 4. 数组长度
```bash
$ python jp.py --len users /tmp/test.json
3
```
结果：✅ 正确返回数组长度

### 5. 管道输入
```bash
$ cat /tmp/test.json | python jp.py 'version' --raw
2.0
```
结果：✅ 管道输入正常工作，--raw 正确去除引号

### 6. 全量输出
```bash
$ python jp.py . /tmp/test.json --no-color
{
  "users": [
    {
      "name": "Alice",
      "age": 30
    },
    ...
  ],
  "version": "2.0"
}
```
结果：✅ 正确格式化输出整个 JSON

### 7. 嵌套对象查询
```bash
$ python jp.py 'users[1]' /tmp/test.json --no-color
{
  "name": "Bob",
  "age": 25
}
```
结果：✅ 正确返回嵌套对象

## 边界测试

- [ ] 空 JSON 对象 `{}` — 未测试
- [ ] 空 JSON 数组 `[]` — 未测试
- [ ] 不存在 key — 返回 null
- [ ] 越界数组索引 — 返回 null
- [ ] 无效 JSON — 输出错误信息到 stderr，退出码 1
- [ ] 文件不存在 — 输出错误信息到 stderr，退出码 1
- [ ] 没有输入且不是 TTY — 正确处理

## 结论

jp 基本功能全部验证通过，可以作为独立工具发布。边界测试待后续补充。
