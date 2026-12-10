# Inspect JSON arrays of API records

[All projects](../README.md) · [Source](../tools/response.py) · [Tests](../tests/test_response.py)

## `fields`

List every observed field name.

```sh
python3 run.py response fields '[{"id":1,"title":"One"},{"id":2}]'
```

```json
["id", "title"]
```

## `common`

Find fields present in every record.

```sh
python3 run.py response common '[{"id":1,"title":"One"},{"id":2}]'
```

```json
["id"]
```

## `missing`

Count absent keys independently of explicit nulls.

```sh
python3 run.py response missing '[{"id":1,"title":"One"},{"id":2}]'
```

```json
{"id": 0, "title": 1}
```
