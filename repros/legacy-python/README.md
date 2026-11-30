# Legacy Python repros

Repros for [#18](https://github.com/RiktigRefactor/RiktigRefactor.Python/issues/18): code that runs on Python 3.8, refactored by `riktig-py` (which reports success), and the result run on 3.8 again.

Each case directory has `input.py` and `command` (the `riktig-py` arguments). To run them all:

```shell
./build-and-test          # once, to build .venv
repros/legacy-python/run  # target defaults to 3.8; pass another version as the first argument
```

| Case | What goes wrong on 3.8 | Host-version dependent? |
|---|---|---|
| 1-starred-tuple-in-for | `for x in *items, None:` is a SyntaxError before 3.9 | No |
| 2-lambda-call-as-decorator | `@(lambda: twice)()` is a SyntaxError before 3.9 (PEP 614) | No |
| 3-inline-all-drops-annotation-side-effects | the `def` is deleted, so its annotations no longer run: prints `42 []` instead of `42 [int, int]` | Yes: refused on a 3.13 host |
| 4-unbound-check-skips-annotations | the original raises `NameError` at import and the result doesn't; contrived | Yes: refused on a 3.13 host |
