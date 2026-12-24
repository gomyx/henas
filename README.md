# henas

A tiny Python checker: bomb ratio for archives, readable in one sitting.

Bomb ratio checks for archives (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Quick start

```sh
python -m henas sample.zip
```

From code:

```python
from main import run

code = run(["--stop", "sample.zip"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## The problem

What goes wrong in practice: a small archive can expand to a huge size (decompression bombs); and separately, tar stores Unix permissions and owners that zip usually does not.

## Setup

```sh
pip install git+https://github.com/gomyx/henas
```

Zero dependencies; requires Python 3.10 or newer.

## Checks

- Entries with ../ in the name can write outside the target directory (zip slip).
- ZIP file names have no fixed encoding unless the UTF-8 flag is set.
- Timestamps in zip have two-second resolution and no time zone.

## Command-line options

| Option | Effect |
|---|---|
| `--apply` | write fixes to a new file |
| `--no-output` | only the exit status matters |
| `--json` | emit a JSON array of findings |
| `--from-stdin` | take input on standard input |

## Not supported

No automatic repair of broken entrys; they are listed instead.

## Common questions

**Large inputs?**
It reads entrys incrementally, so memory use stays low.

**Same input, same output?**
Yes, byte for byte.

**CI friendly?**
Yes; exit status plus optional JSON.

**Why not a full framework?**
This is meant to be dropped into a script without adding a dependency tree.


## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

A small archive can expand to a huge size (decompression bombs). Tar stores Unix permissions and owners that zip usually does not. Entries with ../ in the name can write outside the target directory (zip slip). ZIP file names have no fixed encoding unless the UTF-8 flag is set. Timestamps in zip have two-second resolution and no time zone. The central directory at the end of a zip is the authoritative index.

## Example run

```
[WARN] henas entry=1 a small archive can expand to a huge size (decompression bom
[OK] henas entry=2 tar stores Unix permissions and owners that zip usually does
[WARN] henas entry=3 entries with ../ in the name can write outside the target di
[WARN] henas entry=4 ZIP file names have no fixed encoding unless the UTF-8 flag 
[FIXABLE] henas entry=5 timestamps in zip have two-second resolution and no time zon
[WARN] henas entry=6 the central directory at the end of a zip is the authoritati
[OK] henas entry=7 a small archive can expand to a huge size (decompression bom
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Fails closed; options open it up. Results on stdout, errors on stderr. Stable ordering of results.

## Releases

- No release yet.
