class TicTacToe:

    def __init__(self, n: int):
        self.size = n
        self.hori = [0] * n # 0, 0, 0
        self.vert = [0] * n # 0, 0, 0
        self.diag = 0
        self.reverseDiag = 0

    def move(self, row: int, col: int, player: int) -> int:
        score = 1 if player == 1 else -1
        self.hori[row] += score
        self.vert[col] += score
        if col == row: self.diag += score
        if col + row == self.size - 1: self.reverseDiag += score

        if abs(self.hori[row]) == self.size:
            return player
        elif abs(self.vert[col]) == self.size:
            return player
        elif abs(self.diag) == self.size:
            return player
        elif abs(self.reverseDiag) == self.size:
            return player
        return 0


# Your TicTacToe object will be instantiated and called as such:
# obj = TicTacToe(n)
# param_1 = obj.move(row,col,player)