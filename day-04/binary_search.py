"""Day 4: binary search.

Find the index of a target value in a sorted list, or -1 if absent.
Runs in O(log n) time by halving the search interval each step.
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """Return the index of target in sorted_list, or -1 if not found."""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in [23, 2, 91, 7, 100]:
        print(f"{target}: index {binary_search(numbers, target)}")


if __name__ == "__main__":
    # Self-tests
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23) == 5
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 2) == 0
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 91) == 9
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 7) == -1
    assert binary_search([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 100) == -1
    assert binary_search([], 1) == -1
    assert binary_search([42], 42) == 0
    assert binary_search([42], 7) == -1
    main()
