class Solution:
    def myPow(self, x: float, n: int) -> float:
        def recursion(x, n):
            if n == 0: return 1
            if n % 2:
                return x * self.myPow(x * x, n // 2)
            
            return self.myPow(x * x, n // 2)
        
        if n < 0:
            return 1 / recursion(x, -n)
        return recursion(x, n)