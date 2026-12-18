class Solution:
    def canAliceWin(self, n: int) -> bool:
        cur = n
        isAliceRound = True
        stones = 10
        while True:
            cur -= stones
            if cur < 0:
                return not isAliceRound
            stones -= 1
            isAliceRound = not isAliceRound