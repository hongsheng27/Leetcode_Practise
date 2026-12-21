class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        l = t = 0
        r = b = len(matrix) - 1
        while l < r and t < b:
            for i in range(r - l):
                tmp = matrix[t + i][l]
                matrix[t + i][l] = matrix[b][l + i]
                matrix[b][l + i] = matrix[b - i][r]
                matrix[b - i][r] = matrix[t][r - i]
                matrix[t][r - i] = tmp
            l += 1
            t += 1
            r -= 1
            b -= 1
        