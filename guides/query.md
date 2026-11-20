# Inspect a raw form query without a question mark

[All projects](../README.md) · [Source](../tools/query.py) · [Tests](../tests/test_query.py)

## `pairs`

Decode ordered key and value pairs.

```sh
python3 run.py query pairs '"a=1&a=2&empty="'
```

```json
[["a", "1"], ["a", "2"], ["empty", ""]]
```

## `grouped`

Collect all values for each name.

```sh
python3 run.py query grouped '"a=1&a=2&empty="'
```

```json
{"a": ["1", "2"], "empty": [""]}
```

## `repeated`

List keys appearing more than once.

```sh
python3 run.py query repeated '"a=1&a=2&empty="'
```

```json
["a"]
```
