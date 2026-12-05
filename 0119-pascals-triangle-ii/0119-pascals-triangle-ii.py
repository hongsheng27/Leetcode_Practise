class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        # 1 2 1
        # 1 3 3 1
        if rowIndex == 0: return [1]
        prev = self.getRow(rowIndex - 1)
        prev = prev + [1]
        for i in range(len(prev) - 2, 0, -1):
            prev[i] = prev[i] + prev[i - 1]
        return prev

