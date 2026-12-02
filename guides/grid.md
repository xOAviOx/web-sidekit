# Plan a responsive equal width grid in pixels

[All projects](../README.md) · [Source](../tools/grid.py) · [Tests](../tests/test_grid.py)

## `columns`

Fit the maximum number of columns with a minimum of one.

```sh
python3 run.py grid columns '{"width":1024,"min":260,"gap":24}'
```

```json
3
```

## `track`

Calculate actual width allowing a single column to shrink.

```sh
python3 run.py grid track '{"width":1024,"min":260,"gap":24}'
```

```json
325.3333333333333
```

## `next_width`

Find the breakpoint for an extra column.

```sh
python3 run.py grid next_width '{"width":1024,"min":260,"gap":24}'
```

```json
1112
```
