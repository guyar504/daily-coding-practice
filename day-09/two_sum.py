"""Day 9: two sum.

Given a list of numbers and a target, find the indices of two
numbers that add up to the target. Each input has exactly one
solution, and the same element may not be used twice.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    """Return the indices of the two numbers summing to target.

    One pass with a hash table: for each number, check whether the
    complement (target - number) has been seen already.
    """
    seen: dict[int, int] = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    raise ValueError("no two numbers sum to target")


def main() -> None:
    for nums, target in [([2, 7, 11, 15], 9), ([3, 2, 4], 6), ([3, 3], 6)]:
        print(f"two_sum({nums}, {target}) = {two_sum(nums, target)}")


if __name__ == "__main__":
    # Self-tests
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    assert two_sum([0, 4, 3, 0], 0) == [0, 3]
    main()
