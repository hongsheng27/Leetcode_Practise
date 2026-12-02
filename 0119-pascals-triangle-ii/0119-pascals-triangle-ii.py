class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        if rowIndex == 0: return [1]
        dp = [1, 1]
        for _ in range(rowIndex - 1):
            ans = [1]
            for i in range(1, len(dp)):
                ans += [dp[i] + dp[i - 1]]
            ans += [1]
            dp = ans
        return dp