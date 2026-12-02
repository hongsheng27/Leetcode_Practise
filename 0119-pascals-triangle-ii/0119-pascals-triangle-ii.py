class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        if rowIndex == 0: return [1]

        prev = self.getRow(rowIndex - 1)

        prev += [1]
        for i in range(len(prev) - 2, 0, -1):
            prev[i] = prev[i] + prev[i - 1]
        return prev