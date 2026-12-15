class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        for crs, pre in prerequisites:
            indegree[crs] += 1
            adj[pre].append(crs)

        q = deque()
        visited = set()
        for i in range(len(indegree)):
            if indegree[i] == 0:
                q.append(i)
                visited.add(i)
        while q:
            crs = q.popleft()
            for nei in adj[crs]:
                if nei not in visited:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        q.append(nei)
                        visited.add(nei)
        return len(visited) == numCourses
        
        
