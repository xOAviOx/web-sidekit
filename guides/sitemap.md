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

## `invalid`

Flag entries without an HTTP scheme or hostname.

```sh
python3 run.py sitemap invalid '["https://example.org/?x=1&y=2"]'
```

```json
[]
```

## `entries`

Format escaped URL entries for a sitemap body.

```sh
python3 run.py sitemap entries '["https://example.org/?x=1&y=2"]'
```

```json
["<url><loc>https://example.org/?x=1&amp;y=2</loc></url>"]
```
