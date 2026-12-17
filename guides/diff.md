# Compare two plain text page versions

[All projects](../README.md) · [Source](../tools/diff.py) · [Tests](../tests/test_diff.py)

## `changes`

Generate unified diff lines.

```sh
python3 run.py diff changes '["red\nblue","red\ngreen"]'
```

```json
["--- before", "+++ after", "@@ -1,2 +1,2 @@", " red", "-blue", "+green"]
```

## `similarity`

Estimate line similarity using matching blocks.

```sh
python3 run.py diff similarity '["red\nblue","red\ngreen"]'
```

```json
0.5
```

## `added`

Extract inserted lines including replacement text.

```sh
python3 run.py diff added '["red\nblue","red\ngreen"]'
```

```json
["green"]
```
