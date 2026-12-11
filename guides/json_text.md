# Format and measure JSON payloads

[All projects](../README.md) · [Source](../tools/json_text.py) · [Tests](../tests/test_json_text.py)

## `compact`

Serialize without optional whitespace.

```sh
python3 run.py json_text compact '{"z":"ok","a":true}'
```

```json
"{\"z\":\"ok\",\"a\":true}"
```

## `stable`

Sort object keys recursively for readable snapshots.

```sh
python3 run.py json_text stable '{"z":"ok","a":true}'
```

```json
"{\n  \"a\": true,\n  \"z\": \"ok\"\n}"
```

## `saving`

Measure UTF8 bytes saved versus indented output.

```sh
python3 run.py json_text saving '{"z":"ok","a":true}'
```

```json
9
```
