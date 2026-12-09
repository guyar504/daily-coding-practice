# Day 9: Two Sum（两数之和）

Date: 2026-12-09

## What it does

`two_sum.py` finds two numbers in a list that add up to a given
target and returns their indices. Each input has exactly one
solution, and the same element is never used twice.

## Approach

- One pass with a hash table (`dict`) mapping each number seen so
  far to its index.
- For each number, compute the complement `target - num`. If the
  complement is already in the table, the pair is found.
- Otherwise store the number and its index, and move on.
- This runs in O(n) time and O(n) space, unlike the O(n^2)
  brute-force check of every pair.

## Run

```bash
python3 day-09/two_sum.py
```

The script runs a small set of `assert` self-tests first, then prints
the index pairs for a few sample inputs.
