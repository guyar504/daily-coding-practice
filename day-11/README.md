# Day 11: Linked List（链表）

Date: 2026-12-11

## What it does

`linked_list.py` implements a singly linked list of integers with
`append`, `prepend`, `contains`, `delete`, `reverse`, and `to_list`.

## Approach

- Each `Node` holds one value and a pointer to the next node.
- The list keeps only a `head` pointer; reaching the tail means
  walking the chain from the head.
- `reverse` rewires the pointers in one pass with three pointers
  (previous, current, next), using no extra list.

## Run

```bash
python3 day-11/linked_list.py
```

The script runs a small set of `assert` self-tests first, then prints
the list before and after reversal.
