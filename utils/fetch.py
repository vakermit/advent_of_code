#!/usr/bin/env python3

import re
import requests

# import requests_cache

from pathlib import Path

# from datetime import timedelta
from pycookiecheat import chrome_cookies
from bs4 import BeautifulSoup
from html2text import html2text

REPO_ROOT = Path(__file__).parent.parent


def move_web_archives(srcpath=None):
    if not srcpath:
        srcpath = Path.home() / "Downloads"
    re_mht = re.compile(r"Day (\d+) \- Advent of Code (20\d{2})")

    for file in srcpath.glob("*Advent*.mht*"):
        if not (m := re_mht.match(file.stem)):
            continue

        day, year = (int(i) for i in m.groups())
        daypath = REPO_ROOT / f"{year}" / f"day{day:02}"
        dest = daypath / file.name
        daypath.mkdir(exist_ok=True)

        print(f"found web archive for day {day} of {year}")
        print(f"moving {file} --> {dest}")

        file.rename(dest)


def copy_file(src, dest, parents=True):
    src = Path(src)
    dest = Path(dest)
    if parents:
        dest.parent.mkdir(parents=parents, exist_ok=True)
    with src.open("rb") as fh_src:
        with dest.open("wb") as fh_dest:
            fh_dest.write(fh_src.read())  # good enough for small files


def get_day(day, year, useCached=False):
    url = f"https://adventofcode.com/{year}/day/{day}"
    daypath = REPO_ROOT / f"{year}" / f"day{day:02}"
    template = REPO_ROOT / "templates" / "day.py"
    cachefile = daypath / ".cache" / f"adventofcode_{year}_{day:02}.html"

    print(f"{daypath=}")
    cachefile.parent.mkdir(parents=True, exist_ok=True)

    if useCached and cachefile.exists():
        with cachefile.open("rb") as fh:
            page = fh.read()
    else:
        r = requests.get(url, cookies=cookies)
        # print(f"{r.status_code=}")
        r.raise_for_status()

        # cache
        with cachefile.open("wb") as fh:
            fh.write(r.content)

        page = r.content

    soup = BeautifulSoup(page, "html.parser")

    # question
    questions = soup.find_all("article", class_="day-desc")
    question_file = daypath / "question.txt"
    if questions:
        with question_file.open("w") as fh:
            for desc in questions:
                fh.write(html2text(str(desc)) + "\n\n")

    # input
    input_url = f"{url}/input"
    input_file = daypath / "input.txt"

    if not input_file.exists():
        r = requests.get(input_url, cookies=cookies)
        # print(f"{r.status_code=}")
        r.raise_for_status()

        with input_file.open("wb") as fh:
            fh.write(r.content)

    # day python
    day_py_file = daypath / f"day{day:02}.py"
    if not day_py_file.exists():
        copy_file(template, day_py_file)


# cache_dir = Path(__file__).parent / '.http_cache'
# requests_cache.install_cache(cache_dir,expire_after=timedelta(hours=6))


if __name__ == "__main__":
    baseurl = "https://adventofcode.com/"
    cookies = chrome_cookies(baseurl)

    move_web_archives()

    # for day in range(24,26):
    #     print(f"day {day}")
    #     get_day(day, 2024)

    get_day(1, 2026)
