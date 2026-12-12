# Day 12: Queue（队列）

Date: 2026-12-12

## What it does

`queue.py` implements a first-in, first-out (FIFO) queue of
integers with `enqueue`, `dequeue`, `peek`, `is_empty`, and `len`.

## Approach

- Back the queue with `collections.deque`, which supports O(1)
  appends and pops at both ends. A plain list would make
  `dequeue` O(n), since every element has to shift left.
- `enqueue` appends at the back, `dequeue` pops from the front,
  and `peek` reads the front without removing it.
- `dequeue` and `peek` on an empty queue raise `IndexError`.

## Run

```bash
python3 day-12/queue.py
```

The script runs a small set of `assert` self-tests first, then
enqueues 10, 20, 30 and prints them back in FIFO order.
