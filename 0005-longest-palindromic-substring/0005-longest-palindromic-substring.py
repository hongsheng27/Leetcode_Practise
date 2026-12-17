class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = [[False] * n  for _ in range(n)]
        res = ""

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if (i == j or (j - i == 1 and s[i] == s[j]) or 
                    i + 1 < n and j - 1 >=0 and s[i] == s[j] and dp[i + 1][j - 1]): 
                    dp[i][j] = True
                    if j - i + 1 > len(res):
                        res = s[i:j+1]
        return res