# Explain encoded HTML snippets

[All projects](../README.md) · [Source](../tools/entities.py) · [Tests](../tests/test_entities.py)

## `decode`

Decode HTML character references once.

```sh
python3 run.py entities decode '"&lt;em&gt;Hi&lt;/em&gt;"'
```

```json
"<em>Hi</em>"
```

## `references`

List semicolon terminated entity spellings.

```sh
python3 run.py entities references '"&lt;em&gt;Hi&lt;/em&gt;"'
```

```json
["&lt;", "&gt;", "&lt;", "&gt;"]
```

## `frequency`

Count references by spelling.

```sh
python3 run.py entities frequency '"&lt;em&gt;Hi&lt;/em&gt;"'
```

```json
{"&lt;": 2, "&gt;": 2}
```
