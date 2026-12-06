# Summarize HTTP response codes

[All projects](../README.md) · [Source](../tools/status.py) · [Tests](../tests/test_status.py)

## `classes`

Group counts by status family.

```sh
python3 run.py status classes '[200,200,404,502,304]'
```

```json
{"2xx": 2, "4xx": 1, "5xx": 1, "3xx": 1}
```

## `errors`

Measure fraction of client and server errors.

```sh
python3 run.py status errors '[200,200,404,502,304]'
```

```json
0.4
```

## `redirects`

Locate common redirect responses.

```sh
python3 run.py status redirects '[200,200,404,502,304]'
```

```json
[]
```
