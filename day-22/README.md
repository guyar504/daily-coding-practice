# Day 22: Longest Increasing Subsequence（最长递增子序列）

给定整数数组，求严格递增子序列的最大长度。

## 做法

维护 `tails` 数组：`tails[k]` 是长度为 `k+1` 的递增子序列能取得的
最小结尾值。遍历每个数，用二分查找找到它在 `tails` 中该替换的
位置；若它比所有结尾都大，就接在末尾使长度加一。`tails` 的
最终长度即答案。

- 时间复杂度：O(n log n)
- 空间复杂度：O(n)

## 运行

```bash
python3 day-22/longest_increasing_subsequence.py
```
