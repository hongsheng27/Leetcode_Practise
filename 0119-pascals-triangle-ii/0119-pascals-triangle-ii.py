class Solution:
    def getRow(self, rowIndex: int) -> list[int]:
        # 1 2 1 1
        # 1 3 3 1
        if rowIndex == 0: return [1]
        child = self.getRow(rowIndex - 1)
        newRow = child + [1]
        for i in range(len(newRow) - 2, 0, -1):
            newRow[i] = newRow[i] + newRow[i - 1]
        return newRow

