class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        # left >= right
        # left == right == n // 2
        res = []
        def dfs(leftAmount, rightAmount, path):
            if leftAmount == rightAmount and rightAmount == n:
                res.append("".join(path))
                return 
            if leftAmount <= n:
                path.append("(")
                dfs(leftAmount + 1, rightAmount, path)
                path.pop()

            if rightAmount < leftAmount:
                path.append(")")
                dfs(leftAmount, rightAmount + 1, path)
                path.pop()
        dfs(0, 0, [])
        return res