# Inspect and clean web links

[All projects](../README.md) · [Source](../tools/urls.py) · [Tests](../tests/test_urls.py)

## `parts`

Separate URL components.

```sh
python3 run.py urls parts '"https://example.org/page?utm_source=a&x=2#top"'
```

```json
{"scheme": "https", "netloc": "example.org", "path": "/page", "query": "utm_source=a&x=2", "fragment": "top"}
```

## `host`

Extract a lowercase hostname without port.

```sh
python3 run.py urls host '"https://example.org/page?utm_source=a&x=2#top"'
```

```json
"example.org"
```

## `defrag`

Remove the fragment while preserving query parameters.

```sh
python3 run.py urls defrag '"https://example.org/page?utm_source=a&x=2#top"'
```

```json
"https://example.org/page?utm_source=a&x=2"
```

## `tracking`

Identify common campaign parameters.

```sh
python3 run.py urls tracking '"https://example.org/?foo=1&utm_medium=mail"'
```

```json
["utm_medium"]
```

## `clean`

Drop campaign parameters and reencode form fields.

```sh
python3 run.py urls clean '"https://example.org/?foo=1&utm_medium=mail"'
```

```json
"https://example.org/?foo=1"
```

## `segments`

Decode path segments ignoring empty separators.

```sh
python3 run.py urls segments '"https://example.org/?foo=1&utm_medium=mail"'
```

```json
[]
```
