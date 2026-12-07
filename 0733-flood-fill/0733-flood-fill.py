class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        ROWS, COLS = len(image), len(image[0])
        def dfs(r, c, parentVal):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or image[r][c] != parentVal or image[r][c] == color:
                return
            parent = image[r][c]
            image[r][c] = color
            dfs(r + 1, c, parent)
            dfs(r - 1, c, parent)
            dfs(r, c + 1, parent)
            dfs(r, c - 1, parent)
        dfs(sr, sc, image[sr][sc])
        return image