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

## `ragged`

Locate record indices with widths unlike the header.

```sh
python3 run.py tables ragged '"id,name\n1,Ada\n2"'
```

```json
[2]
```

## `columns`

Detect repeated header names.

```sh
python3 run.py tables columns '"id,name\n1,Ada\n2"'
```

```json
[]
```
