# Web Sidekit

Transform URLs, HTTP metadata, page content and frontend measurements locally.

## Try it

Use Python 3.11 or newer. No dependencies, network access or setup required.
Run `python3 run.py` to browse projects, then `python3 run.py PROJECT` for commands.
Pass one JSON value as the last argument or pipe JSON into standard input.
Each guide includes runnable examples. Array indices start at zero unless indicated.

```sh
python3 run.py urls parts '"https://example.org/page?utm_source=a&x=2#top"'
```

Run all tests with `python3 -m unittest discover -s tests`.
These utilities are for small, well-formed inputs. Check the guides for units and conventions.

## Example library

Run `python3 examples.py` to browse projects and `python3 examples.py PROJECT`
to list named inputs and compatible commands. For example, try the following
from the repository root.

```sh
python3 examples.py urls parts-bare
python3 examples.py urls parts-bare --input-only | python3 run.py urls parts
```

The [JSON fixtures](examples/) contain sample inputs and recorded outputs.
The test suite replays these snapshots to catch changes in behavior. They
supplement the independently specified unit tests.

## History

This collection was generated with Codex on December 17, 2026. Earlier Git author
dates are retrospective calendar assignments. The committer timestamps reflect
when the commits were created.

## Projects

| Project | Purpose |
| --- | --- |
| [urls](guides/urls.md) | Inspect and clean web links |
| [query](guides/query.md) | Inspect a raw form query without a question mark |
| [links](guides/links.md) | Resolve relative document links |
| [slugs](guides/slugs.md) | Create readable page identifiers |
| [escaping](guides/escaping.md) | Escape text for HTML and URLs |
| [entities](guides/entities.md) | Explain encoded HTML snippets |
| [copy](guides/copy.md) | Estimate space and reading effort for page copy |
| [headings](guides/headings.md) | Audit ordered heading levels |
| [alt_text](guides/alt_text.md) | Review image alternative text fields |
| [colors](guides/colors.md) | Convert CSS hex colors without alpha |
| [type_scale](guides/type_scale.md) | Build a modular CSS type scale |
| [grid](guides/grid.md) | Plan a responsive equal width grid in pixels |
| [images](guides/images.md) | Resize image dimensions while preserving aspect ratio |
| [budget](guides/budget.md) | Audit an uncompressed asset budget in bytes |
| [latency](guides/latency.md) | Summarize response time samples in milliseconds |
| [status](guides/status.md) | Summarize HTTP response codes |
| [headers](guides/headers.md) | Inspect HTTP header name and value pairs |
| [http_dates](guides/http_dates.md) | Work with UTC epoch seconds for HTTP dates |
| [pagination](guides/pagination.md) | Build page controls for an offset API |
| [response](guides/response.md) | Inspect JSON arrays of API records |
| [json_text](guides/json_text.md) | Format and measure JSON payloads |
| [tables](guides/tables.md) | Inspect CSV exports pasted as text |
| [data_uri](guides/data_uri.md) | Embed short UTF8 text assets as data URLs |
| [domains](guides/domains.md) | Format internationalized hostnames using Python IDNA |
| [sitemap](guides/sitemap.md) | Prepare XML entries for small URL lists |
| [diff](guides/diff.md) | Compare two plain text page versions |
