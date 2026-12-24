# Day 24: Word Break（单词拆分）

给定字符串 `s` 和词典，判断 `s` 能否拆成词典里单词的拼接，
词典里的单词可以重复使用。

## 做法

DP：`dp[i]` 表示 `s[:i]` 能否被拆分，`dp[0] = True`。
`dp[i]` 为真当且仅当存在 `j < i` 使 `dp[j]` 为真且 `s[j:i]`
在词典中。内层只回看最长单词长度以内的 `j`，省掉无效切分。

- 时间复杂度：O(n × max_word_len)
- 空间复杂度：O(n)

## 运行

```bash
python3 day-24/word_break.py
```
