# Create readable page identifiers

[All projects](../README.md) · [Source](../tools/slugs.py) · [Tests](../tests/test_slugs.py)

## `words`

Extract casefolded Unicode word groups.

```sh
python3 run.py slugs words '"Crème brûlée 101!"'
```

```json
["crème", "brûlée", "101"]
```

## `slug`

Join words with hyphens.

```sh
python3 run.py slugs slug '"Crème brûlée 101!"'
```

```json
"crème-brûlée-101"
```

## `path`

Percent encode the slug as one path segment.

```sh
python3 run.py slugs path '"Crème brûlée 101!"'
```

```json
"/cr%C3%A8me-br%C3%BBl%C3%A9e-101"
```
