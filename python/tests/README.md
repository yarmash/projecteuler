tests
=====

pytest coverage for Python solutions and related helpers. One `test_pNNN.py`
per problem, importing from `pNNN` directly; bare asserts, no classes or
fixtures.

Running
-------

The suite runs through the development environment. From the `python/`
directory:

```sh
uv run pytest
```

Naming
------

Every Project Euler statement carries a worked example: a smaller limit, a
sample input with its answer, a table of intermediate values. A test built
from those values is named `test_example`, whichever callable it exercises,
and a file holds at most one of them. Tests whose values are ours rather than
the statement's are named after the callable they cover.
