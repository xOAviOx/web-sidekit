# Build a modular CSS type scale

[All projects](../README.md) · [Source](../tools/type_scale.py) · [Tests](../tests/test_type_scale.py)

## `pixels`

Generate sizes starting at the base.

```sh
python3 run.py type_scale pixels '{"base":16,"ratio":1.25,"steps":4}'
```

```json
[16.0, 20.0, 25.0, 31.25]
```

## `rem`

Convert sizes using the base as the root font size.

```sh
python3 run.py type_scale rem '{"base":16,"ratio":1.25,"steps":4}'
```

```json
[1.0, 1.25, 1.5625, 1.9531]
```

## `variables`

Generate CSS custom property declarations.

```sh
python3 run.py type_scale variables '{"base":16,"ratio":1.25,"steps":4}'
```

```json
["--size-0: 1rem;", "--size-1: 1.25rem;", "--size-2: 1.5625rem;", "--size-3: 1.9531rem;"]
```
