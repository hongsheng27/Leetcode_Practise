class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True
        wordSet = set(wordDict)
        newS = "X" + s
        for i in range(1, len(newS)):
            for j in range(i):
                if dp[j] and newS[j + 1: i + 1] in wordSet:
                    dp[i] = True
        return dp[-1]