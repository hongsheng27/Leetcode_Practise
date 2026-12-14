class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        left = top = 0
        right = bottom = n - 1
        
        while left < right and top < bottom:
            for i in range(bottom - top):
                tmp = matrix[top + i][left]
                matrix[top + i][left] = matrix[bottom][left + i]
                matrix[bottom][left + i] = matrix[bottom - i][right]
                matrix[bottom - i][right] = matrix[top][right - i]
                matrix[top][right - i] = tmp

            top += 1
            left += 1
            right -= 1
            bottom -= 1
        

