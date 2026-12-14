class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        q = deque([beginWord])
        wordSet = set(wordList)
        visited = set()
        parents = {}
        while q:
            levelVisited = set()
            for _ in range(len(q)):
                word = q.popleft()
                for i in range(len(word)):
                    for j in range(ord('a'), ord('z') + 1):
                        nei = word[:i] + chr(j) + word[i+1:]
                        if nei in wordSet and nei not in visited:
                            if nei not in levelVisited:
                                q.append(nei)
                            levelVisited.add(nei)
                            if nei not in parents:
                                parents[nei] = []
                            parents[nei].append(word)
            visited |= levelVisited
        print(parents)
        
        res = []
        def dfs(word, path):
            if word == beginWord:
                res.append(path[::-1])
                return
            if word in parents:
                for nei in parents[word]:
                    path.append(nei)
                    dfs(nei, path)
                    path.pop()
        dfs(endWord, [endWord])
        return res


