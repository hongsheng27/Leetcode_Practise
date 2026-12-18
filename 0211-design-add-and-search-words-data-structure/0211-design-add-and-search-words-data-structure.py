class TriesNode:
    def __init__(self):
        self.neis = {} # 2: TriesNode
        self.isEnd = False
class WordDictionary:
    def __init__(self):
        self.root = TriesNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.neis:
                cur.neis[ch] = TriesNode()
            cur = cur.neis[ch]
        cur.isEnd = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i >= len(word):
                return node.isEnd
            ch = word[i]
            
            if ch == ".":
                for val, nei in node.neis.items():
                    if dfs(nei, i + 1):
                        return True
            if ch not in node.neis:
                return False
            return dfs(node.neis[ch], i + 1)
        return dfs(self.root, 0)


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)