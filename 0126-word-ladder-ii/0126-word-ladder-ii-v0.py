class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        # is visited, means visited path have shortest steps, just skip itself
        adj = {}
        for word in wordList:
            for i in range(len(word)):
                key = word[:i] + "*" + word[i + 1:]
                if key not in adj:
                    adj[key] = []
                adj[key].append(word)
        q = deque([beginWord])
        visited = set()
        parents = {}
        found = False
        while q and not found:
            levelVisited = set()
            for _ in range(len(q)):
                word = q.popleft()
                for i in range(len(word)):
                    key = word[:i] + "*" + word[i+1:]
                    if key in adj:
                        for nei in adj[key]:
                            if nei in visited: continue
                            if nei not in levelVisited:
                                q.append(nei)
                            if nei not in parents:
                                parents[nei] = []
                            parents[nei].append(word)
                            levelVisited.add(nei)
                            if endWord == nei: found = True
            visited |= levelVisited    
        if not found: return []
        res = []
        def dfs(word, path):
            if word == beginWord:
                res.append(path[::-1])
                return
            for nei in parents[word]:
                path.append(nei)
                dfs(nei, path)
                path.pop()
        dfs(endWord, [endWord])
        return res

