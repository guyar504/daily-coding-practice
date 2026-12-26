# Day 26: Longest Palindromic Subsequence（最长回文子序列）

给定字符串 `s`，返回它的最长回文子序列的长度。
子序列不要求连续，但相对顺序不能变。

## 做法

区间 DP：`dp[i][j]` 表示 `s[i:j+1]` 内的最长回文子序列长度。
两端字符相同，`dp[i][j] = dp[i+1][j-1] + 2`；否则
`dp[i][j] = max(dp[i+1][j], dp[i][j-1])`，即丢掉一端。
按区间长度从小到大填表，保证子区间先算好。

和 Day 25 的 LCS 是亲戚：答案也等于 `s` 与 `reverse(s)` 的 LCS 长度，
但区间 DP 是这题更直接的写法。

- 时间复杂度：O(n²)
- 空间复杂度：O(n²)

## 运行

```bash
python3 day-26/longest_palindromic_subsequence.py
```
