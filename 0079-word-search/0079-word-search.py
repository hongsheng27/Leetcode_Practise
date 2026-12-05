class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        def dfs(r, c, i, visited):
            # base case
            if (i >= len(word) or r < 0 or c < 0 or
                r >= ROWS or c >= COLS or board[r][c] != word[i] or
                (r, c) in visited):
                return False
            # print(board[r][c], r, c)
            if i == len(word) - 1 and board[r][c] == word[i]:
                return True
            visited.add((r, c))
            isPath = (dfs(r + 1, c, i + 1, visited) or
                      dfs(r - 1, c, i + 1, visited) or
                      dfs(r, c + 1, i + 1, visited) or
                      dfs(r, c - 1, i + 1, visited))
            visited.remove((r, c))
            return isPath
        for r in range(ROWS):
            for c in range(COLS):
                 if dfs(r, c, 0, set()):
                    return True
        return False

        # [["A","B","C","E"],
        # ["S","F","E","S"],
        # ["A","D","E","E"]]