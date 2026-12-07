class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        ROWS, COLS = len(image), len(image[0])
        original = image[sr][sc]
        def dfs(r, c):
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or image[r][c] != original or image[r][c] == color:
                return
            image[r][c] = color
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
        dfs(sr, sc)
        return image