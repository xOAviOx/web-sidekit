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
