class Solution:
    def cutOffTree(self, forest: list[list[int]]) -> int:
        # make order map, [(height, r, c)]
        ROWS, COLS = len(forest), len(forest[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        orders = []
        for r in range(ROWS):
            for c in range(COLS):
                if forest[r][c] < 2: continue
                orders.append((forest[r][c], r, c))
        orders.sort()
        # bfs from start to target, and calculate steps
        def bfs(startR, startC, targetR, targetC):
            q = deque([(startR, startC)])
            visited = set([(startR, startC)])
            steps = 0
            while q:
                for _ in range(len(q)):
                    r, c = q.popleft()
                    if (r, c) == (targetR, targetC): return steps
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if nr < 0 or nc < 0 or nr >= ROWS or nc >= COLS or forest[nr][nc] <= 0 or (nr, nc) in visited:
                            continue
                        q.append((nr, nc))
                        visited.add((nr, nc))
                steps += 1
            return -1
        res = 0
        res += bfs(0, 0, orders[0][1], orders[0][2])
        if res == -1: return -1

        for i in range(len(orders) - 1):
            _, r, c = orders[i] 
            _, targetR, targetC = orders[i + 1]
            steps = bfs(r, c, targetR, targetC)
            if steps == -1: return -1
            res += steps
        return res

                    
