"""Day 24: Word Break（单词拆分）。

给定字符串 s 和词典，判断 s 能否拆成词典里单词的拼接
（词典里的单词可以重复使用）。
做法：DP，dp[i] 表示 s[:i] 能否被拆分；dp[0]=True，
dp[i] 为真当且仅当存在 j<i 使 dp[j] 为真且 s[j:i] 在词典中。
时间复杂度 O(n^2)，空间复杂度 O(n)。
"""


def word_break(s: str, word_dict: list[str]) -> bool:
    words = set(word_dict)
    max_len = max((len(w) for w in words), default=0)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    for i in range(1, len(s) + 1):
        for j in range(max(0, i - max_len), i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[len(s)]


if __name__ == "__main__":
    assert word_break("leetcode", ["leet", "code"]) is True
    assert word_break("applepenapple", ["apple", "pen"]) is True
    assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    assert word_break("", ["a"]) is True
    assert word_break("a", []) is False
    assert word_break("aaaaaaa", ["aaaa", "aaa"]) is True
    print("All tests passed.")
