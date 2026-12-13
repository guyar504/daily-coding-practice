# Day 13: Merge Sort（归并排序）

Date: 2026-12-13

## What it does

`merge_sort.py` sorts a list of integers in ascending order and
returns a new list, leaving the input unchanged.

## Approach

- Divide: split the list in half until each piece has at most one
  element, which is trivially sorted.
- Conquer: recursively sort each half.
- Merge: walk both sorted halves with two pointers, always taking
  the smaller front element; ties take from the left half first,
  which keeps the sort stable.
- Runs in O(n log n) time and O(n) extra space.

## Run

```bash
python3 day-13/merge_sort.py
```

The script runs a small set of `assert` self-tests first, then
prints a few sample sorts.
