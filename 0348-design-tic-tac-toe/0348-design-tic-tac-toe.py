class TicTacToe:

    def __init__(self, n: int):
        self.size = n
        self.hori = [0] * n # 0, 0, 0
        self.virt = [0] * n # 0, 0, 0
        self.dia = 0
        self.reverseDia = 0

    def move(self, row: int, col: int, player: int) -> int:
        score = 1 if player == 1 else -1
        self.hori[col] += score
        self.virt[row] += score
        if col == row: self.dia += score
        if col + row == self.size - 1: self.reverseDia += score

        if abs(self.hori[col]) == self.size:
            return 1 if self.hori[col] > 0 else 2
        elif abs(self.virt[row]) == self.size:
            return 1 if self.virt[row] > 0 else 2
        elif abs(self.dia) == self.size:
            return 1 if self.dia > 0 else 2
        elif abs(self.reverseDia) == self.size:
            return 1 if self.reverseDia > 0 else 2
        return 0


# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)