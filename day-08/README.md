# Day 8: Fibonacci Numbers（斐波那契数列）

Date: 2026-12-08

## What it does

`fibonacci.py` computes the nth Fibonacci number, where
`fib(0) = 0`, `fib(1) = 1` and `fib(n) = fib(n-1) + fib(n-2)`.

## Approach

- `fib_recursive` is the direct recursive definition. It is easy
  to read but runs in exponential time, because the same values
  are recomputed many times.
- `fib_memoized` adds `functools.lru_cache`, so each value is
  computed once and reused. The same recursion then runs in
  linear time and handles `fib(30)` instantly.
- Negative `n` raises `ValueError` in both versions.

## Run

```bash
python3 day-08/fibonacci.py
```

The script runs a small set of `assert` self-tests first, then prints
`fib(0)` through `fib(10)`.
