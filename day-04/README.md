# Day 4: Binary Search（二分查找）

Date: 2026-12-04

## What it does

`binary_search.py` finds the index of a target value in a sorted list,
or returns `-1` if the target is absent.

## Approach

- Keep a search interval `[left, right]` over the sorted list.
- Each step, compare the target with the middle element:
  - equal: found, return its index;
  - middle is smaller: the target must be on the right, move `left` past `mid`;
  - middle is larger: the target must be on the left, move `right` before `mid`.
- The interval halves every step, so the search runs in O(log n) time.
- The list must be sorted beforehand; an empty list returns `-1`.

## Run

```bash
python3 day-04/binary_search.py
```

The script runs a small set of `assert` self-tests first, then prints
the index found for a few sample targets.
