class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        for equation, value in zip(equations, values):
            first, second = equation
            adj[first].append((second, value))
            adj[second].append((first, 1 / value))

        def dfs(start, target, visited):
            # base vase
            if start == target: return 1

            for nei, weight in adj[start]:
                if nei in visited: continue
                visited.add(nei)
                ans = dfs(nei, target, visited)
                if ans != -1:
                    return weight * ans
            return -1
        
        res = []
        for first, second in queries:
            if first not in adj or second not in adj: 
                res.append(-1)
                continue
            res.append(dfs(first, second, {first}))
        return res

        

