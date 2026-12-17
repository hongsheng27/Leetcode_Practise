class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        # 0
        # 01
        # 0110
        # 01101001
        #.   I

        if n == 1: return 0
        parent = self.kthGrammar(n - 1, (k + 1) // 2)
        return parent if k % 2 else 1 - parent

       