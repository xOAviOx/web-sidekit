# Resize image dimensions while preserving aspect ratio

[All projects](../README.md) · [Source](../tools/images.py) · [Tests](../tests/test_images.py)

## `ratio`

Reduce width and height to an integer ratio.

```sh
python3 run.py images ratio '{"width":1920,"height":1080,"target":640}'
```

```json
[16, 9]
```

## `scaled`

Compute rounded dimensions for the target width.

```sh
python3 run.py images scaled '{"width":1920,"height":1080,"target":640}'
```

```json
[640, 360]
```

## `raw`

Estimate uncompressed RGBA bytes after resizing.

```sh
python3 run.py images raw '{"width":1920,"height":1080,"target":640}'
```

```json
921600
```
