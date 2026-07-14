# llm-prompt-cache-key-stability-checker-20260714

检测会破坏 LLM prompt cache 命中率的时间戳、UUID、用户路径和 session ID。

## 解决的痛点
Prompt caching 能省钱，但前缀中一个易变字段就会导致每次请求都 miss。

## 为什么现在值得做
各大模型厂商都在提供缓存优惠，Agent 提示词发布前需要快速预检。

## 安装 / 运行
不需要第三方依赖，Python 3.10+ 即可。

```bash
python llm-prompt-cache-key-stability-checker-20260714.py --help
python llm-prompt-cache-key-stability-checker-20260714.py examples/prompt.txt
```

## 示例
```bash
python llm-prompt-cache-key-stability-checker-20260714.py examples/prompt.txt
```

## 自检
```bash
python -m unittest discover -s tests -v
```

## 路线图
- 估算美元影响
- 自动建议稳定前缀改写
- 增加 JSON 输出

## License
MIT
