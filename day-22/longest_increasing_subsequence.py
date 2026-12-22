"""Day 22: Longest Increasing Subsequence（最长递增子序列）。

给定整数数组，求严格递增子序列的最大长度。
做法：维护 tails 数组，tails[k] 是长度为 k+1 的递增子序列
能取得的最小结尾值；每个数用二分查找找到它该替换的位置。
tails 的长度即答案。
时间复杂度 O(n log n)，空间复杂度 O(n)。
"""

from bisect import bisect_left


def length_of_lis(nums: list[int]) -> int:
    tails: list[int] = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_lis([7, 7, 7, 7]) == 1
    assert length_of_lis([]) == 0
    assert length_of_lis([1, 2, 3, 4, 5]) == 5
    assert length_of_lis([5, 4, 3, 2, 1]) == 1
    print("All tests passed.")
