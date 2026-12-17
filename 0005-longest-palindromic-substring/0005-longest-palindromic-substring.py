class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = [[False] * n  for _ in range(n)]
        res = (0, 0)

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if (i == j or (j - i == 1 and s[i] == s[j]) or 
                    i + 1 < n and j - 1 >=0 and s[i] == s[j] and dp[i + 1][j - 1]): 
                    dp[i][j] = True
                    if j - i > res[1] - res[0]:
                        res = (i, j)
        return s[res[0]:res[1]+1]