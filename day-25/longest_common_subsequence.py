"""Day 25: Longest Common Subsequence（最长公共子序列）。

给定两个字符串 text1 和 text2，返回它们的最长公共子序列的长度；
没有公共子序列时返回 0。子序列不要求连续，但相对顺序不能变。
做法：DP，dp[i][j] 表示 text1[:i] 与 text2[:j] 的 LCS 长度；
末字符相同则 dp[i][j] = dp[i-1][j-1] + 1，
否则取 dp[i-1][j] 与 dp[i][j-1] 的较大者。
这里只保留两行滚动数组，空间 O(min(m, n))。
时间复杂度 O(m * n)。
"""


def longest_common_subsequence(text1: str, text2: str) -> int:
    # 让 text2 做较短的那个，滚动数组更小
    if len(text2) > len(text1):
        text1, text2 = text2, text1
    prev = [0] * (len(text2) + 1)
    for ch1 in text1:
        cur = [0] * (len(text2) + 1)
        for j, ch2 in enumerate(text2, start=1):
            if ch1 == ch2:
                cur[j] = prev[j - 1] + 1
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev = cur
    return prev[len(text2)]


if __name__ == "__main__":
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence("abc", "def") == 0
    assert longest_common_subsequence("", "abc") == 0
    assert longest_common_subsequence("abc", "") == 0
    assert longest_common_subsequence("bsbininm", "jmjkbkjkv") == 1
    assert longest_common_subsequence("ezupkr", "ubmrapg") == 2
    print("All tests passed.")
