class Solution:
    def prisonAfterNDays(self, cells: list[int], n: int) -> list[int]:
        cellsMap = {tuple(cells): 0}
        states = [cells]
        time = 1
        start = 0
        while time <= n:
            newCells = [0] * len(cells)
            for i in range(1, len(cells) - 1):
                newCells[i] = 1 if cells[i - 1] == cells[i + 1] else 0
            if tuple(newCells) in cellsMap: 
                start = cellsMap[tuple(newCells)]
                cyleLen = time - start
                return states[start + (n - start) % cyleLen]
            cellsMap[tuple(newCells)] = time
            states.append(newCells)
            cells = newCells
            time += 1
        return cells
        
