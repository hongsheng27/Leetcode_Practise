class Solution:
    def myPow(self, x: float, n: int) -> float:
        # 2 ** 10 => 4 ** 5 => 4 * 16 ** 2 => 4 * 256 ** 1
        # 3 ** 10 => 9 ** 5
        if n == 0:
            return 1.0
        if n < 0: return 1.0 / self.myPow(x, -n)

        if n % 2 == 1:
            return x * self.myPow(x * x, n // 2)
        
        return self.myPow(x * x, n // 2)