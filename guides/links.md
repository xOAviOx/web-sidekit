# Resolve relative document links

[All projects](../README.md) · [Source](../tools/links.py) · [Tests](../tests/test_links.py)

## `absolute`

Expand references against a base URL.

```sh
python3 run.py links absolute '{"base":"https://example.net/docs/a","links":["b","/","https://x.test"]}'
```

```json
["https://example.net/docs/b", "https://example.net/", "https://x.test"]
```
