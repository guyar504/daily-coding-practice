"""Day 21: Edit Distance (编辑距离)

Given two strings, find the minimum number of single-character
insertions, deletions, or substitutions to turn one into the other.

Approach: dynamic programming. dp[i][j] is the distance between
word1[:i] and word2[:j]. If the last characters match, no new
operation is needed; otherwise take the cheapest of delete,
insert, and substitute. Only the previous row is kept.
Time O(len(word1) * len(word2)), space O(len(word2)).
"""


def edit_distance(word1: str, word2: str) -> int:
    # prev[j] = distance between "" and word2[:j] (j insertions)
    prev = list(range(len(word2) + 1))
    for i, ch1 in enumerate(word1, start=1):
        cur = [i] + [0] * len(word2)
        for j, ch2 in enumerate(word2, start=1):
            if ch1 == ch2:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(
                    prev[j],      # delete ch1
                    cur[j - 1],   # insert ch2
                    prev[j - 1],  # substitute ch1 -> ch2
                )
        prev = cur
    return prev[len(word2)]


if __name__ == "__main__":
    assert edit_distance("horse", "ros") == 3        # classic example
    assert edit_distance("intention", "execution") == 5
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "") == 3             # delete all
    assert edit_distance("", "abc") == 3             # insert all
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("same", "same") == 0
    print("All tests passed.")
