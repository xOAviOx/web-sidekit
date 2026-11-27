# Audit ordered heading levels

[All projects](../README.md) · [Source](../tools/headings.py) · [Tests](../tests/test_headings.py)

## `skips`

Locate downward hierarchy jumps larger than one.

```sh
python3 run.py headings skips '[1,2,4,2]'
```

```json
[2]
```
