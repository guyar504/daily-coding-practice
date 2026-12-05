# Day 5: Insertion Sort（插入排序）

Date: 2026-12-05

## What it does

`insertion_sort.py` sorts a list of integers into ascending order
using insertion sort, returning a new list and leaving the input unchanged.

## Approach

- Walk through the list from left to right; the part before the
  current element is already sorted.
- Take the current element as the key and shift larger elements
  one step to the right until the key's correct position opens up.
- Insert the key there and move on to the next element.
- Worst case is O(n^2) comparisons and moves; an already-sorted
  list costs only O(n), and the sort is stable.

## Run

```bash
python3 day-05/insertion_sort.py
```

The script runs a small set of `assert` self-tests first, then prints
a few sample lists before and after sorting.
