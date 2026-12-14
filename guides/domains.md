# Format internationalized hostnames using Python IDNA

[All projects](../README.md) · [Source](../tools/domains.py) · [Tests](../tests/test_domains.py)

## `ascii_host`

Convert a Unicode host to lowercase ASCII.

```sh
python3 run.py domains ascii_host '"bücher.example"'
```

```json
"xn--bcher-kva.example"
```

## `unicode_host`

Decode ASCII labels for human display.

```sh
python3 run.py domains unicode_host '"bücher.example"'
```

```json
"bücher.example"
```

## `labels`

List labels from top level inward.

```sh
python3 run.py domains labels '"bücher.example"'
```

```json
["example", "xn--bcher-kva"]
```
