class Solution:
    def myPow(self, x: float, n: int) -> float:
        def recursion(x, n):
            # base
            if n == 0: return 1
            if n % 2:
                return x * recursion(x * x, n // 2)
            return recursion(x * x, n // 2)
            
        if n < 0:
            return 1 / recursion(x, -n)
        return recursion(x, n)
        