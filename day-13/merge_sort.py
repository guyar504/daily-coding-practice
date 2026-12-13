"""Day 13: merge sort.

Sort a list by divide and conquer: split it in half, sort each
half recursively, then merge the two sorted halves.
"""


def merge(left: list[int], right: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list."""
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(values: list[int]) -> list[int]:
    """Return a new list with the values sorted in ascending order."""
    if len(values) <= 1:
        return list(values)
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return merge(left, right)


def main() -> None:
    for values in [[5, 2, 9, 1, 7], [3, 3, 1], []]:
        print(f"merge_sort({values}) = {merge_sort(values)}")


if __name__ == "__main__":
    # Self-tests
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert merge_sort([3, 3, 1]) == [1, 3, 3]
    assert merge_sort([9, 8, 7, 6, 5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert merge_sort([-2, 0, -5, 3]) == [-5, -2, 0, 3]
    assert merge([1, 4], [2, 3]) == [1, 2, 3, 4]
    main()
