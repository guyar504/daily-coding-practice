# Day 21: Edit Distance（编辑距离）

把一个字符串变成另一个字符串，每次可插入、删除或替换一个字符，
求最少操作次数。

## 做法

动态规划：`dp[i][j]` 表示 `word1[:i]` 变成 `word2[:j]` 的最少操作数。
末尾字符相同则 `dp[i][j] = dp[i-1][j-1]`；不同则在删除、插入、替换
三种操作里取最小再加 1。实现只保留上一行，滚动更新。

- 时间复杂度：O(len(word1) × len(word2))
- 空间复杂度：O(len(word2))

## 运行

```bash
python3 day-21/edit_distance.py
```
