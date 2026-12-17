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
