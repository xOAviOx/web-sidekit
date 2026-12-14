# Format internationalized hostnames using Python IDNA

[All projects](../README.md) · [Source](../tools/domains.py) · [Tests](../tests/test_domains.py)

## `ascii_host`

Convert a Unicode host to lowercase ASCII.

```sh
python3 run.py domains ascii_host '"bücher.example"'
```

```json
"xn--bcher-kva.example"
```
