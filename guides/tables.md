# Inspect CSV exports pasted as text

[All projects](../README.md) · [Source](../tools/tables.py) · [Tests](../tests/test_tables.py)

## `parse`

Decode rows including quoted delimiters.

```sh
python3 run.py tables parse '"id,name\n1,Ada\n2"'
```

```json
[["id", "name"], ["1", "Ada"], ["2"]]
```
