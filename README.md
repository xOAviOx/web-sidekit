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

## HTML entity explorer

Find named references, aliases and code points without opening a browser.
A full entity name is case-sensitive. Use quotes around shell arguments
containing an ampersand or a semicolon.

```sh
python3 reference.py '&copy;'
python3 reference.py U+00A9
python3 reference.py double arrow --limit 3
```

Search by entity, character, code point or keywords. When a code point
occurs inside a multi-character expansion, the entire expansion is returned.
The reference covers 1,511 distinct expansions of semicolon-terminated names
in [Python's HTML5 table](https://docs.python.org/3/library/html.entities.html).
Related forms are grouped by Unicode case folding in the data files.
See the [Python license](PYTHON-LICENSE) and [Unicode terms](UNICODE-LICENSE).


The reference is an automated batch import. Each data commit adds one
indexed record to the JSON Lines collection. Author dates were deliberately
spread across earlier calendar dates for the profile graph. These dates
do not represent separate work sessions. The committer timestamps record
the actual import date.

## HTTP and encoding catalog

Search the frozen Python 3.14 standard library tables for HTTP reason phrases,
filename suffixes and legacy HTML references. The MIME table covers the
built-in mappings before system overrides. Legacy references are
case-sensitive. Prefer the semicolon-terminated spelling when writing HTML.

```sh
python3 catalog.py status 404
python3 catalog.py mime .png
python3 catalog.py legacy '&copy'
```

These records were generated from `http.HTTPStatus`, `mimetypes.types_map`
and `html.entities.html5` under the [Python license](PYTHON-LICENSE).
The same retrospective import convention applies to this catalog.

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
