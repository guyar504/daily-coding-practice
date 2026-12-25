# Day 25: Longest Common Subsequence（最长公共子序列）

给定两个字符串 `text1` 和 `text2`，返回它们的最长公共子序列的长度；
没有公共子序列时返回 0。子序列不要求连续，但相对顺序不能变。

## 做法

DP：`dp[i][j]` 表示 `text1[:i]` 与 `text2[:j]` 的 LCS 长度。
末字符相同，`dp[i][j] = dp[i-1][j-1] + 1`；否则
`dp[i][j] = max(dp[i-1][j], dp[i][j-1])`，即丢掉某一边的末字符。
实现里只保留两行滚动数组，并让较短的字符串做列。

- 时间复杂度：O(m × n)
- 空间复杂度：O(min(m, n))

## 运行

```bash
python3 day-25/longest_common_subsequence.py
```
