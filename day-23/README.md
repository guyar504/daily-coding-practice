# Day 23: 0-1 Knapsack（0-1 背包）

给定物品的重量与价值和背包容量，每件物品最多取一次，
求能装下的最大总价值。

## 做法

一维 DP：`dp[c]` 是容量为 `c` 时能取得的最大价值。对每件
物品，把容量从大到小更新 `dp[c] = max(dp[c], dp[c-w] + v)`；
倒序保证每件物品只被用一次，不会重复取同一件。

- 时间复杂度：O(n × capacity)
- 空间复杂度：O(capacity)

## 运行

```bash
python3 day-23/knapsack.py
```
