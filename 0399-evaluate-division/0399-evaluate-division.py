class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = defaultdict(list)
        # adj = {
        # a: [(b, 3)]
        # }    
        for equation, value in zip(equations, values):
            first, second = equation
            adj[first].append((second, value))
            adj[second].append((first, 1 / value))
       
        def dfs(ch, target, visited):
            # base case
            if ch not in adj or target not in adj: return -1.0
            if ch == target: return 1.0
            visited.add(ch)
            for nei, value in adj[ch]:
                if nei in visited: continue
                total = value * dfs(nei, target, visited)
                if total > 0: return total
            
            return -1.0

        res = []
        for first, second in queries:
            res.append(dfs(first,second, set()))
        return res

