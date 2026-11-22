projecteuler
============

My working notebook of [Project Euler](https://projecteuler.net) solutions.

Most of the solutions are written in Python, with a smaller set of experiments
in Go, Perl, Scheme and others. The Python side is the main trail through the
problems: one file per puzzle, shared helpers where they are useful.

[![Project Euler profile](https://projecteuler.net/profile/doer.png)](https://projecteuler.net/profile/doer.png)

What is in here
---------------

- `python/` - the main collection, currently 100+ `pNNN.py` solutions.
- `python/utils.py` - shared helpers.
- `python/tests/` - pytest coverage for selected solutions and helpers.
- `c/`, `go/`, `java/`, `perl/`, `scheme/` - alternate-language solutions and
  quick comparisons for a handful of problems.
- `data/` - input files used by Euler problems, such as matrices, words,
  poker hands, Sudoku grids, and cipher text.
- `doc/` - downloaded Project Euler overview PDFs for some solved problems.
- `answers` - known numeric answers, one per line, useful for quick checks.

Python code structure
---------------------

The Python project lives in `python/` and uses `uv` for its development
environment, but the solutions themselves are regular scripts. Each defines
`solve()`, which returns the answer; running the file prints it.
Alternate-language solutions use whatever entry point the language requires,
such as `main` in C, Go and Java.

`python/tests/README.md` covers the test suite and how to run it.

Why this exists
---------------

Project Euler is half math puzzle, half programming exercise. This repository
keeps the trail of both: direct brute-force scripts where that is the honest
solution, tighter number-theory code where the puzzle demands it, and the odd
alternate-language version when performance or curiosity makes that more fun.
