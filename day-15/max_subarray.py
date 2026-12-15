"""Day 15: maximum subarray.

Find the largest sum of any contiguous subarray, using Kadane's
algorithm: one pass, keeping the best sum ending at each position.
"""


def max_subarray(values: list[int]) -> int:
    """Return the largest sum of any contiguous non-empty subarray."""
    if not values:
        raise ValueError("values must not be empty")
    best = current = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def main() -> None:
    for values in [[-2, 1, -3, 4, -1, 2, 1, -5, 4], [1], [5, 4, -1, 7, 8]]:
        print(f"max_subarray({values}) = {max_subarray(values)}")


if __name__ == "__main__":
    # Self-tests
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    assert max_subarray([-3, -1, -2]) == -1
    assert max_subarray([2, -1, 2]) == 3
    assert max_subarray([0, 0, 0]) == 0
    main()
