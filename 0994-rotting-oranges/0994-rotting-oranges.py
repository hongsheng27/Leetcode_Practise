class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        # put every (r, c) = 2 into queue
        # muti bfs, add visited, every 1 rotten, amount -= 1, record every round after end of for _ in range(q)
        # if amount != 0 return -1, or return round
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        q = deque()
        fresh = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        minutes = 0
        while q and fresh:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or
                        grid[nr][nc] != 1): continue
                    q.append((nr, nc))
                    grid[nr][nc] = 2
                    fresh -= 1
            minutes += 1
        return -1 if fresh != 0 else minutes
                     
                
        

