# Summarize response time samples in milliseconds

[All projects](../README.md) · [Source](../tools/latency.py) · [Tests](../tests/test_latency.py)

## `median`

Estimate typical latency.

```sh
python3 run.py latency median '[12,13,25,55,180]'
```

```json
25
```

## `p95`

Compute nearest rank 95th percentile.

```sh
python3 run.py latency p95 '[12,13,25,55,180]'
```

```json
180
```

## `spread`

Measure distance between median and worst response.

```sh
python3 run.py latency spread '[12,13,25,55,180]'
```

```json
155
```
