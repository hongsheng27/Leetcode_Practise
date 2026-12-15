class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        for crs, pre in prerequisites:
            indegree[crs] += 1
            adj[pre].append(crs)

        q = deque()
        taken = 0
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
                taken += 1
        while q:
            crs = q.popleft()
            for nei in adj[crs]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
                    taken += 1
        return taken == numCourses
        
        
