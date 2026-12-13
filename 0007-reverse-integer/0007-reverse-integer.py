class Solution:
    def reverse(self, x: int) -> int:
        UPPER = 2 ** 31 - 1
        BOTTOM = -(2 ** 31)
        res = 0
        
        while x:
            digit =int(math.fmod(x, 10))
            if (res > (UPPER - digit) / 10 or
                res < (BOTTOM - digit) / 10):
                return 0
            res = res * 10 + digit
            x = int(x / 10)
        return res


