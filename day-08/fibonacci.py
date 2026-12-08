"""Day 8: Fibonacci numbers.

Compute the nth Fibonacci number two ways: plain recursion, and
recursion with memoization. The memoized version turns the
exponential naive recursion into linear time.
"""

from functools import lru_cache


def fib_recursive(n: int) -> int:
    """Return the nth Fibonacci number (fib(0) = 0, fib(1) = 1)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


@lru_cache(maxsize=None)
def fib_memoized(n: int) -> int:
    """Return the nth Fibonacci number, with results cached."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fib_memoized(n - 1) + fib_memoized(n - 2)


def main() -> None:
    for n in range(11):
        print(f"fib({n}) = {fib_memoized(n)}")


if __name__ == "__main__":
    # Self-tests
    assert fib_recursive(0) == 0
    assert fib_recursive(1) == 1
    assert fib_recursive(2) == 1
    assert fib_recursive(10) == 55
    assert fib_memoized(0) == 0
    assert fib_memoized(1) == 1
    assert fib_memoized(10) == 55
    assert fib_memoized(30) == 832040
    assert [fib_memoized(n) for n in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
    main()
