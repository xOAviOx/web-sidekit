# Estimate space and reading effort for page copy

[All projects](../README.md) · [Source](../tools/copy.py) · [Tests](../tests/test_copy.py)

## `words`

Count whitespace separated tokens.

```sh
python3 run.py copy words '"Small pages load quickly."'
```

```json
4
```

## `seconds`

Estimate reading seconds at 200 words per minute.

```sh
python3 run.py copy seconds '"Small pages load quickly."'
```

```json
2
```

## `bytes_utf8`

Measure uncompressed UTF8 bytes.

```sh
python3 run.py copy bytes_utf8 '"Small pages load quickly."'
```

```json
25
```
