#!/usr/bin/env python3

import click
from pathlib import Path
from jinja2 import Environment, PackageLoader
from pycookiecheat import chrome_cookies
import requests


def make_day(day, year=2022):
    base_url = f"https://adventofcode.com/{year}/day/{day}"

    sess = requests.Session()
    cookies = chrome_cookies(base_url)
    sess.cookies.update(cookies)

    question = sess.get(base_url)
    # question = requests.get(base_url, cookies=cookies)

    base_dir = Path(__file__).parent
    daydir = base_dir / f"day{day:02}"

    daydir.mkdir(exist_ok=True)
    print(daydir)

    env = Environment(loader=PackageLoader("AOC"))


make_day(3)
