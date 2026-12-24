# Fastest Run-Length Decoder in Python 3.13

[![Fastest Run-Length Decoder in Python 3.13](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mola000011/rle-decoder-mola-20261224/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mola000011/rle-decoder-mola-20261224/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A minimal, stdlib-only Python 3.13 run-length decoder built for the
[make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8):
it decodes one line such as `a3b2c1` into `aaabbc`, as fast as possible.

## Approach

Byte-level parsing with no regular expressions. The input line is split
into its letters and its counts with two C-speed `bytes.translate`
passes (digits deleted for the letters, letters blanked to spaces for
the counts), each run is expanded by bytes multiplication against a
precomputed table of single-byte objects, and everything is joined once.
Adjacent pairs with the same letter stay separate runs, so `a2a3`
correctly decodes to `aaaaa`.

The grader mounts one test file in `MAKEFUN_INPUT_DIR` (default
`/input`) and expects the decoded bytes in `MAKEFUN_OUTPUT_DIR`
(default `/output`) under the same id, followed by a single LF.

## Run

```sh
python3 -P -s main.py
```

## Local results

- All 6 public examples pass, verified in two clean runs from scratch
  (foreign cwd, `python3 -P -s`), byte-identical outputs (sha256 matched
  across runs).
- Benchmarked locally against a regex reference implementation on six
  patterns (long runs, many short runs, multi-digit counts, mostly
  ones, the 72,000-pair practice line, the 100,000-pair / 1,000,000-letter
  full-size line): faster on every pattern, 1.05x–1.47x by median CPU
  time of whole-process runs.

## License

MIT
