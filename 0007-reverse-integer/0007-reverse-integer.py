class Solution:
    def reverse(self, x: int) -> int:
        UPPER = 2 ** 31 - 1
        BOTTOM = -(2 ** 31)
        res = 0
        isPositive = True
        if x < 0:
            x = -x
            isPositive = False
        while x:
            digit = x % 10
            if res > (UPPER - digit) / 10:
                return 0
            res = res * 10 + digit
            x = x // 10

        return res if isPositive else -res


