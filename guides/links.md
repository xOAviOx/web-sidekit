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

## `external`

Select URLs on different hostnames.

```sh
python3 run.py links external '{"base":"https://example.net/docs/a","links":["b","/","https://x.test"]}'
```

```json
["https://x.test"]
```

## `pages`

Deduplicate resolved URLs after removing fragments.

```sh
python3 run.py links pages '{"base":"https://example.net/docs/a","links":["b","/","https://x.test"]}'
```

```json
["https://example.net/docs/b", "https://example.net/", "https://x.test"]
```
