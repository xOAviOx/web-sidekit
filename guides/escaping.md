# Escape text for HTML and URLs

[All projects](../README.md) · [Source](../tools/escaping.py) · [Tests](../tests/test_escaping.py)

## `content`

Escape HTML text nodes.

```sh
python3 run.py escaping content '"a & b"'
```

```json
"a &amp; b"
```

## `attribute`

Escape content inside quoted HTML attributes.

```sh
python3 run.py escaping attribute '"a & b"'
```

```json
"a &amp; b"
```

## `component`

Encode a single URL component.

```sh
python3 run.py escaping component '"a & b"'
```

```json
"a%20%26%20b"
```
