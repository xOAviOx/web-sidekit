# Audit an uncompressed asset budget in bytes

[All projects](../README.md) · [Source](../tools/budget.py) · [Tests](../tests/test_budget.py)

## `total`

Sum all resource sizes.

```sh
python3 run.py budget total '{"limit":10000,"files":{"app.js":8500,"theme.css":2100}}'
```

```json
10600
```

## `excess`

Calculate bytes above budget.

```sh
python3 run.py budget excess '{"limit":10000,"files":{"app.js":8500,"theme.css":2100}}'
```

```json
600
```
