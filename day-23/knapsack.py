"""Day 23: 0-1 Knapsack（0-1 背包）。

给定物品的重量与价值和背包容量，每件物品最多取一次，
求能装下的最大总价值。
做法：一维 DP，dp[c] 是容量为 c 时的最大价值；对每件物品
把容量从大到小更新，保证每件物品只被用一次。
时间复杂度 O(n * capacity)，空间复杂度 O(capacity)。
"""


def knapsack(weights: list[int], values: list[int], capacity: int) -> int:
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


if __name__ == "__main__":
    assert knapsack([1, 3, 4], [15, 20, 30], 4) == 35
    assert knapsack([2, 3, 4, 5], [3, 4, 5, 6], 5) == 7
    assert knapsack([], [], 10) == 0
    assert knapsack([5], [10], 4) == 0
    assert knapsack([1, 2, 3], [6, 10, 12], 5) == 22
    assert knapsack([3, 4, 5], [2, 3, 4], 0) == 0
    print("All tests passed.")
