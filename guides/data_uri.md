# Embed short UTF8 text assets as data URLs

[All projects](../README.md) · [Source](../tools/data_uri.py) · [Tests](../tests/test_data_uri.py)

## `percent`

Build a percent encoded text URL.

```sh
python3 run.py data_uri percent '"a,b c"'
```

```json
"data:text/plain;charset=utf-8,a%2Cb%20c"
```

## `encoded`

Build a base64 text URL.

```sh
python3 run.py data_uri encoded '"a,b c"'
```

```json
"data:text/plain;charset=utf-8;base64,YSxiIGM="
```

## `shortest`

Choose the shorter representation.

```sh
python3 run.py data_uri shortest '"a,b c"'
```

```json
"data:text/plain;charset=utf-8,a%2Cb%20c"
```
