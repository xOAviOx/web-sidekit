# Prepare XML entries for small URL lists

[All projects](../README.md) · [Source](../tools/sitemap.py) · [Tests](../tests/test_sitemap.py)

## `unique`

Strip fragments and deduplicate in order.

```sh
python3 run.py sitemap unique '["https://example.org/?x=1&y=2"]'
```

```json
["https://example.org/?x=1&y=2"]
```
