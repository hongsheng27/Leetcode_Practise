class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        def nextDay(days):
            newDays = [0] * len(days)
            for i in range(1, len(days) - 1):
                newDays[i] = 1 if days[i - 1] == days[i + 1] else 0
            return newDays
        seen = {tuple(cells): 0}
        states = [cells]
        time = 1
        start = 0
        while time <= n:
            newCells = nextDay(cells)
            if tuple(newCells) in seen: 
                start = seen[tuple(newCells)]
                cyleLen = time - start
                return states[start + (n - start) % cyleLen]
            seen[tuple(newCells)] = time
            states.append(newCells)
            cells = newCells
            time += 1
        return cells
        
