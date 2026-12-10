# Tiny LIS — Shortest Python Subsequence Solver

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Nacre04/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Nacre04/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Shortest Python solution for the [Tiny LIS](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817) bounty: for each test case, print the length of the longest strictly increasing subsequence.

## Solution

Patience sorting, O(N log N): keep `a`, the smallest possible tail of an increasing subsequence of each length. For each number `x`, `bisect_left` finds where `x` replaces a tail (strictly increasing, so equal values replace, never extend). The answer is `len(a)`. `main.py` is **249 bytes**.

## Run

```sh
python3 main.py
```

Reads the single case from `/input/<id>.in` and writes the answers to `/output/<id>.out`.
