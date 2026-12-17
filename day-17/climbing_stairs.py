"""Day 17: climbing stairs.

Count the ways to climb n steps when each move covers 1 or 2
steps, using dynamic programming with two rolling variables.
"""


def climb_stairs(n: int) -> int:
    """Return the number of ways to climb n steps, 1 or 2 at a time."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    two_back, one_back = 1, 1
    for _ in range(2, n + 1):
        two_back, one_back = one_back, one_back + two_back
    return one_back


def main() -> None:
    for n in range(1, 11):
        print(f"climb_stairs({n}) = {climb_stairs(n)}")


if __name__ == "__main__":
    # Self-tests
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(4) == 5
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    assert climb_stairs(20) == 10946
    main()
