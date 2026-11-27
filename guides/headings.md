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

## `roots`

Locate all level one headings.

```sh
python3 run.py headings roots '[1,2,4,2]'
```

```json
[0]
```

## `outline`

Render a plain text indent preview.

```sh
python3 run.py headings outline '[1,2,4,2]'
```

```json
["h1", "  h2", "      h4", "  h2"]
```
