# Review image alternative text fields

[All projects](../README.md) · [Source](../tools/alt_text.py) · [Tests](../tests/test_alt_text.py)

## `missing`

Locate images without an alt key.

```sh
python3 run.py alt_text missing '[{"src":"x.png"},{"alt":"logo"},{"alt":""}]'
```

```json
[0]
```

## `empty`

Locate intentionally blank or whitespace only alternatives.

```sh
python3 run.py alt_text empty '[{"src":"x.png"},{"alt":"logo"},{"alt":""}]'
```

```json
[2]
```

## `filenames`

Flag alternative text ending in an image extension.

```sh
python3 run.py alt_text filenames '[{"src":"x.png"},{"alt":"logo"},{"alt":""}]'
```

```json
[]
```
