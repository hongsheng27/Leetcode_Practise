class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        LEFT = TOP = 0
        RIGHT = BOTTOM = n - 1
        
        while LEFT < RIGHT and TOP < BOTTOM:
            for i in range(BOTTOM - TOP):
                tmp = matrix[TOP + i][LEFT]
                matrix[TOP + i][LEFT] = matrix[BOTTOM][LEFT + i]
                matrix[BOTTOM][LEFT + i] = matrix[BOTTOM - i][RIGHT]
                matrix[BOTTOM - i][RIGHT] = matrix[TOP][RIGHT - i]
                matrix[TOP][RIGHT - i] = tmp

            TOP += 1
            LEFT += 1
            RIGHT -= 1
            BOTTOM -= 1
        

