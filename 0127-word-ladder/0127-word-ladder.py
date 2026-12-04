class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        if endWord not in wordList: return 0
        board = defaultdict(list) # {"*ot": ["hot"]}
        for word in wordList:
            for i in range(len(word)):
                key = word[:i] + "*" + word[i + 1:]
                board[key].append(word)
        q = deque([beginWord])
        visited = set([beginWord])
        steps = 0
        while q:
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord: return steps + 1
                keys = []
                for i in range(len(word)):
                    keys.append(word[:i] + "*" + word[i + 1:])
                for key in keys:
                    for neis in board[key]:
                        if neis in visited: continue
                        q.append(neis)
                        visited.add(neis)
            steps += 1
        return 0
