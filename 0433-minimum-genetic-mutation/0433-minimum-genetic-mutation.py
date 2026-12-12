class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        adj = {}
        for gene in bank:
            for i in range(len(gene)):
                key = gene[:i] + "*" + gene[i + 1:]
                if key not in adj:
                    adj[key] = []
                adj[key].append(gene)
        q = deque([startGene])
        visited = set([startGene])
        res = 0
        while q:
            for _ in range(len(q)):
                gene = q.popleft()
                if gene == endGene: return res
                for i in range(len(gene)):
                    key = gene[:i] + "*" + gene[i + 1:]
                    if key not in adj: continue
                    for nei in adj[key]:
                        if nei in visited: continue
                        q.append(nei)
                        visited.add(nei)
            res += 1
        return -1
