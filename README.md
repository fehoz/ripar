# ripar

ripar is a small Python tool for cookie flag on HTTP exchanges: it reads input, reports what it finds, and exits with a clear status code.

ripar: compact http utility for cookie flag (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: Access-Control-Allow-Origin cannot be '*' when credentials are included, and redirects drop or keep the method depending on the status code.

## Usage

```sh
python -m ripar input.http
```

Or from code:

```python
from main import run

status = run(["--fix", "data.http"])
print(status)
```

Exit status is 0 when every request passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- Vary: Origin is needed when the allowed origin depends on the request.
- Header names are case-insensitive but some proxies still mangle them.
- A 304 response carries no body, so validators matter.

## Install

```sh
pip install git+https://github.com/fehoz/ripar
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--max N` | stop after N requests |
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |

## Limitations

Locale-specific formats are detected but not converted.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Access-Control-Allow-Origin cannot be '*' when credentials are included. Redirects drop or keep the method depending on the status code. Vary: Origin is needed when the allowed origin depends on the request. Header names are case-insensitive but some proxies still mangle them. A 304 response carries no body, so validators matter. A CORS preflight is only sent for non-simple methods or headers.

## Example report

```
ripar: request 1: ok - Access-Control-Allow-Origin cannot be '*' when credentials a
ripar: request 2: ok - redirects drop or keep the method depending on the status co
ripar: request 3: warn - Vary: Origin is needed when the allowed origin depends on th
ripar: request 4: fix - header names are case-insensitive but some proxies still man
ripar: request 5: fix - a 304 response carries no body, so validators matter
ripar: request 6: ok - a CORS preflight is only sent for non-simple methods or head
ripar: request 7: fix - Access-Control-Allow-Origin cannot be '*' when credentials a
ripar: request 8: fix - redirects drop or keep the method depending on the status co
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
