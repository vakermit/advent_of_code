# Utils

Utilities for working with Advent of Code puzzles.

## fetch.py

Automates downloading puzzle content from [adventofcode.com](https://adventofcode.com/).

### What It Does

For a given day and year, `fetch.py`:

1. **Downloads the puzzle description** — Fetches the HTML from the puzzle page, converts it to plain text via `html2text`, and saves it as `question.txt` in the day's directory.
2. **Downloads your puzzle input** — Fetches your personalized input from `/day/N/input` and saves it as `input.txt`. Only downloads if the file doesn't already exist (inputs are unique per user and don't change).
3. **Creates a solution stub** — Copies `templates/day.py` into the day's directory as `dayNN.py` if one doesn't exist yet.
4. **Caches the HTML** — Stores the raw HTML in a `.cache/` subdirectory so you can re-run without hitting the server.
5. **Moves web archives** — Scans `~/Downloads` for any `.mhtml` files matching AoC page names and moves them into the correct year/day directory.

### Authentication

The script uses [`pycookiecheat`](https://github.com/n8henrie/pycookiecheat) to grab your adventofcode.com session cookie directly from Chrome. You need to be logged into adventofcode.com in Chrome for this to work.

### Dependencies

```
requests
beautifulsoup4
html2text
pycookiecheat
```

### Usage

Edit the `__main__` block at the bottom to set the day and year you want to fetch, then run:

```bash
python utils/fetch.py
```

For example, to fetch day 1 of 2025:

```python
if __name__ == "__main__":
    baseurl = "https://adventofcode.com/"
    cookies = chrome_cookies(baseurl)

    move_web_archives()
    get_day(1, 2025)
```

### Caching

The script has a simple file-based caching strategy:

- **Puzzle HTML** is cached in `YYYY/dayNN/.cache/` — pass `useCached=True` to `get_day()` to read from cache instead of hitting the server.
- **Puzzle input** is never re-downloaded if `input.txt` already exists (your input is unique and permanent).

### Directory Structure Created

```
2025/
  day01/
    .cache/
      adventofcode_2025_01.html    # cached raw HTML
    day01.py                        # solution stub (from templates/day.py)
    input.txt                       # your puzzle input
    question.txt                    # puzzle description as plain text
```
