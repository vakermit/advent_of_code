# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com/) puzzles, written in Python.

## What is Advent of Code?

[Advent of Code](https://adventofcode.com/) is an annual set of programming puzzles created by [Eric Wastl](https://github.com/topaz) that runs every December. Started in **2015**, it's become one of the most popular programming challenges in the world — hundreds of thousands of people participate each year.

Each day releases a two-part puzzle. Part 1 introduces the problem; Part 2 adds a twist that usually requires rethinking your approach. Every puzzle is designed to have a solution that completes in at most 15 seconds on ten-year-old hardware. You can solve them in any language you want.

People use AoC for all kinds of things: learning a new language, interview prep, friendly competitions with coworkers, university coursework, or just keeping their problem-solving skills sharp during the holidays.

### Notable History

- **2015** — First year. Eric Wastl built the whole thing: puzzles, site, infrastructure.
- **2015–2024** — Ran 25 days every December with a global leaderboard.
- **2025** — After ten years, two big changes: puzzles now end mid-December instead of running through the 25th, and the global leaderboard was removed. Private leaderboards still exist. The leaderboard had become a source of stress — some participants resorted to DDoS attacks and other behavior far outside the spirit of the event.
- **AI policy** — AoC explicitly discourages using AI to solve puzzles. As Eric puts it: *"If you send a friend to the gym on your behalf, would you expect to get stronger?"*

### Talks and Videos

- [Eric Wastl — Advent of Code: Behind the Scenes | Oredev 2019](https://youtu.be/bS9882S0ZHs?si=YCaVjSQVO8IHEWwn) — Eric talks about how AoC works behind the scenes, the infrastructure, and the design philosophy behind the puzzles.

## Repository Structure

Solutions are organized by year and day:

```
2015/           # 2015 solutions
2020/           # 2020 solutions
2021/           # 2021 solutions
2022/           # 2022 solutions
2023/           # 2023 solutions
2024/           # 2024 solutions (complete)
2025/           # 2025 solutions
templates/      # Template files for new day solutions
utils/          # Puzzle fetcher and utilities (see utils/README.md)
```

Each day's directory typically contains:

- `dayNN.py` — Solution code
- `input.txt` — Puzzle input
- `question.txt` — Puzzle description (plain text)
- `test_input.txt` — Example input from the puzzle description (when applicable)

## Progress

| Year | Days Completed |
|------|---------------|
| 2015 | 5 |
| 2020 | 1 |
| 2021 | 17 |
| 2022 | 19 |
| 2023 | 5 |
| 2024 | 25 |
| 2025 | 4 |

## Utilities

The `utils/` directory contains a fetch script that automates downloading puzzle inputs and descriptions from the AoC site. See [utils/README.md](utils/README.md) for details.

## Running Solutions

Each solution is a standalone Python script:

```bash
cd 2024/day01
python day01.py
```

Most solutions read from `input.txt` in the same directory.

## Links

- [Advent of Code](https://adventofcode.com/)
- [AoC Subreddit](https://www.reddit.com/r/adventofcode/)
- [Eric Wastl on GitHub](https://github.com/topaz)
