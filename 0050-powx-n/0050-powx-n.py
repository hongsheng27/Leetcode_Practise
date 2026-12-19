class Solution:
    def myPow(self, x: float, n: int) -> float:
        isNegative = False
        if n < 0:
            isNegative = True
           
        def generate(x, n):
            if n == 0: return 1
            if n % 2:
                return x * self.myPow(x * x, n // 2)
            
            return self.myPow(x * x, n // 2)
        if not isNegative: 
            return generate(x, n)
        else:
            n = -n
            return 1 / generate(x, n)