def longest_common_subsequence(a, b):
    m, n = len(a), len(b)
    # dp[i][j] = longest common subsequence of a[:i] and b[:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1  # both letters match: extend the match
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])  # drop one letter from either side
    return dp[m][n]


assert longest_common_subsequence("abcde", "ace") == 3
assert longest_common_subsequence("abc", "abc") == 3
assert longest_common_subsequence("abc", "def") == 0
assert longest_common_subsequence("bsbininm", "jmjkbkjkv") == 1
print("23 python ok")
