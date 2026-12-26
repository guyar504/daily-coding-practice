"""Day 26: Longest Palindromic Subsequence（最长回文子序列）。

给定字符串 s，返回它的最长回文子序列的长度。
子序列不要求连续，但相对顺序不能变。
做法：区间 DP，dp[i][j] 表示 s[i:j+1] 内的最长回文子序列长度；
s[i] == s[j] 时 dp[i][j] = dp[i+1][j-1] + 2，
否则 dp[i][j] = max(dp[i+1][j], dp[i][j-1])。
按区间长度从小到大填表，空间 O(n^2)，时间 O(n^2)。
这题和 Day 25 的 LCS 是亲戚：答案也等于 s 与 reverse(s) 的 LCS 长度。
"""


def longest_palindromic_subsequence(s: str) -> int:
    n = len(s)
    if n == 0:
        return 0
    dp = [[0] * n for _ in range(n)]
    for i in range(n):
        dp[i][i] = 1
    # 按区间长度从 2 到 n 填表，保证子区间先算好
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j]:
                dp[i][j] = dp[i + 1][j - 1] + 2 if length > 2 else 2
            else:
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])
    return dp[0][n - 1]


if __name__ == "__main__":
    assert longest_palindromic_subsequence("bbbab") == 4
    assert longest_palindromic_subsequence("cbbd") == 2
    assert longest_palindromic_subsequence("a") == 1
    assert longest_palindromic_subsequence("") == 0
    assert longest_palindromic_subsequence("abcde") == 1
    assert longest_palindromic_subsequence("agbdba") == 5
    assert longest_palindromic_subsequence("racecar") == 7
    print("All tests passed.")
