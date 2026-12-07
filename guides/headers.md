# Inspect HTTP header name and value pairs

[All projects](../README.md) · [Source](../tools/headers.py) · [Tests](../tests/test_headers.py)

## `normalized`

Lowercase field names and trim values.

```sh
python3 run.py headers normalized '[["Content-Type","text/html"],["X-T","abc"]]'
```

```json
[["content-type", "text/html"], ["x-t", "abc"]]
```

## `duplicates`

Find repeated field names ignoring case.

```sh
python3 run.py headers duplicates '[["Content-Type","text/html"],["X-T","abc"]]'
```

```json
[]
```

## `size`

Estimate HTTP 1 header bytes with Latin1 and final CRLF.

```sh
python3 run.py headers size '[["Content-Type","text/html"],["X-T","abc"]]'
```

```json
37
```
