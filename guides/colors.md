# Convert CSS hex colors without alpha

[All projects](../README.md) · [Source](../tools/colors.py) · [Tests](../tests/test_colors.py)

## `rgb`

Expand three or six digit colors into RGB channels.

```sh
python3 run.py colors rgb '"#336699"'
```

```json
[51, 102, 153]
```

## `hsl`

Convert to degrees and percentage HSL components.

```sh
python3 run.py colors hsl '"#336699"'
```

```json
[210.0, 50.0, 40.0]
```

## `inverse`

Invert RGB channels and output full hex.

```sh
python3 run.py colors inverse '"#336699"'
```

```json
"#cc9966"
```

## `luminance`

Compute relative luminance in sRGB.

```sh
python3 run.py colors luminance '"#1c3855"'
```

```json
0.03731100234257491
```

## `contrast`

Compute contrast ratios against black and white.

```sh
python3 run.py colors contrast '"#1c3855"'
```

```json
{"black": 1.746, "white": 12.026}
```

## `foreground`

Choose black or white text by higher contrast.

```sh
python3 run.py colors foreground '"#1c3855"'
```

```json
"white"
```
