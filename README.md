# AI 知识库 · 文档导入示例

把一条笔记整理成格式统一的记录。示例会检查输入、合并多余空白，再生成用于去重的 SHA-256 指纹。只用 Python 标准库，无需数据库、模型或账号。

[查看实现](examples/secure_ingest.py) · [查看测试](tests/test_secure_ingest.py)

## 运行示例

下载并解压源码，在仓库根目录用 Python 3.10 或更高版本运行。

```sh
python3 examples/secure_ingest.py
```

脚本处理一条虚构的技术笔记，输出标题、正文、来源类型和一个 64 位十六进制指纹。它只演示写入前的步骤，不会连接知识库或保存文件。

## 试一试重复内容

在仓库根目录启动 Python，粘贴下面的代码。

```python
from examples.secure_ingest import validate_payload

first = validate_payload({"title": "读书笔记", "content": "索引   与检索"})
second = validate_payload({"title": "读书笔记", "content": "索引 与检索"})

print(first.content)  # 索引 与检索
print(first.fingerprint == second.fingerprint)  # True
```

规范化后，标题、正文和来源类型都相同的文档会得到相同的指纹。修改正文或来源类型后再比较，结果会变成 `False`。

## 输入规则

| 字段 | 规则 |
| --- | --- |
| `title` | 必填，最多 200 个字符 |
| `content` | 必填，最多 20,000 个字符 |
| `source_type` | 省略时取 `demo`，最多 40 个字符 |

示例会拒绝密码、令牌等字段，并在上面三项中检查部分密钥格式。**输出保留原文，请只用虚构资料。** 指纹用于比较内容，无法隐藏正文，规则也无法识别所有隐私信息。

## 运行测试

```sh
python3 -m unittest discover -s tests -v
```
