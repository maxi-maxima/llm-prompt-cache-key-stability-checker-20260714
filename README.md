# llm-prompt-cache-key-stability-checker-20260714

Finds timestamps, UUIDs, user paths, and session IDs that ruin LLM prompt cache hit rates.

## Pain point
Prompt caching saves real money, but a single volatile prefix can make every request miss the cache.

## Why now
Vendors increasingly expose prompt caching discounts; developers need a quick preflight before shipping agent prompts.

## Install / run
No third-party packages are required. Python 3.10+ is enough.

```bash
python llm-prompt-cache-key-stability-checker-20260714.py --help
python llm-prompt-cache-key-stability-checker-20260714.py examples/prompt.txt
```

## Example
```bash
python llm-prompt-cache-key-stability-checker-20260714.py examples/prompt.txt
```

## Self-check
```bash
python -m unittest discover -s tests -v
```

## Roadmap
- Estimate dollar impact
- Suggest stable prefix rewrites
- Add JSON output

## License
MIT
