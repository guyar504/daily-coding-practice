# Day 15: Maximum Subarray（最大子数组和）

Date: 2026-12-15

## What it does

`max_subarray.py` finds the largest sum of any contiguous,
non-empty subarray of a list of integers.

## Approach

- Kadane's algorithm, one pass through the list.
- `current` is the best sum of a subarray ending at the current
  position: either extend the previous run, or start fresh here.
- `best` keeps the largest `current` seen so far.
- Runs in O(n) time and O(1) extra space. An empty list raises
  `ValueError`; an all-negative list returns its largest element.

## Run

```bash
python3 day-15/max_subarray.py
```

The script runs a small set of `assert` self-tests first, then
prints the maximum subarray sum for a few sample lists.
