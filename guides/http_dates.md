# Work with UTC epoch seconds for HTTP dates

[All projects](../README.md) · [Source](../tools/http_dates.py) · [Tests](../tests/test_http_dates.py)

## `header`

Format an HTTP date in GMT.

```sh
python3 run.py http_dates header 1700000000
```

```json
"Tue, 14 Nov 2023 22:13:20 GMT"
```

## `iso`

Format the same instant as ISO UTC.

```sh
python3 run.py http_dates iso 1700000000
```

```json
"2023-11-14T22:13:20Z"
```

## `millis`

Convert to JavaScript milliseconds.

```sh
python3 run.py http_dates millis 1700000000
```

```json
1700000000000
```
