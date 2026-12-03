class Solution:
    def myPow(self, x: float, n: int) -> float:
        # 2 ** 10 => 4 ** 5 => 4 * 16 ** 2 => 4 * 256 ** 1
        # 3 ** 10 => 9 ** 5
        if n == 0: return 1
        def recursion(x, n):
            # base case
            if n == 1: return x
            if n % 2:
                return x * recursion(x * x, n // 2)
            else:
                return recursion(x * x, n // 2)
        if n < 0:
            return 1 / recursion(x, -n)
        return recursion(x, n)