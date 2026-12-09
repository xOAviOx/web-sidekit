# Build page controls for an offset API

[All projects](../README.md) · [Source](../tools/pagination.py) · [Tests](../tests/test_pagination.py)

## `pages`

Count pages at the requested size.

```sh
python3 run.py pagination pages '{"count":37,"size":10,"page":2}'
```

```json
4
```

## `window`

Convert a one based page to offset and limit.

```sh
python3 run.py pagination window '{"count":37,"size":10,"page":2}'
```

```json
{"offset": 10, "limit": 10}
```

## `neighbors`

Generate up to two page links on either side.

```sh
python3 run.py pagination neighbors '{"count":37,"size":10,"page":2}'
```

```json
[1, 2, 3, 4]
```
