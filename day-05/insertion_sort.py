"""Day 5: insertion sort.

Sort a list in place by inserting each element into its correct
position among the already-sorted prefix. Runs in O(n^2) time
in the worst case and O(n) on an already-sorted list.
"""


def insertion_sort(values: list[int]) -> list[int]:
    """Return a new list with the elements of values in ascending order."""
    result = list(values)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def main() -> None:
    for sample in [[5, 2, 9, 1, 7], [3, 1, 2], [], [42]]:
        print(f"{sample} -> {insertion_sort(sample)}")


if __name__ == "__main__":
    # Self-tests
    assert insertion_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert insertion_sort([3, 1, 2]) == [1, 2, 3]
    assert insertion_sort([1, 2, 3]) == [1, 2, 3]
    assert insertion_sort([3, 2, 1]) == [1, 2, 3]
    assert insertion_sort([]) == []
    assert insertion_sort([42]) == [42]
    assert insertion_sort([4, 4, 2, 2, 1]) == [1, 2, 2, 4, 4]
    assert insertion_sort([-3, 0, -1, 5]) == [-3, -1, 0, 5]
    main()
