# Day 17: Climbing Stairs（爬楼梯）

Date: 2026-12-17

## What it does

`climbing_stairs.py` counts the ways to climb `n` steps when each
move covers 1 or 2 steps.

## Approach

- Dynamic programming: the last move is either a single step from
  step `n - 1` or a double step from step `n - 2`, so
  `ways(n) = ways(n - 1) + ways(n - 2)`.
- Only the previous two answers are needed, so two rolling
  variables replace a full table: O(n) time, O(1) space.
- `ways(0) = ways(1) = 1`; negative `n` raises `ValueError`.

## Run

```bash
python3 day-17/climbing_stairs.py
```

The script runs a small set of `assert` self-tests first, then
prints the number of ways for 1 to 10 steps.
