class Node:
    def __init__(self):
        self.neis = {} # "a": Node
        self.isEnd = False
class Trie:
    def __init__(self):
        self.dummy = Node()

    def insert(self, word: str) -> None:
        tail = self.dummy
        for ch in word:
            if ch not in tail.neis:
                tail.neis[ch] = Node()
            tail = tail.neis[ch]
        tail.isEnd = True

    def search(self, word: str) -> bool:
        tail = self.dummy
        for ch in word:
            if ch not in tail.neis:
                return False
            tail = tail.neis[ch]
        return tail.isEnd
        
    def startsWith(self, prefix: str) -> bool:
        tail = self.dummy
        for ch in prefix:
            if ch not in tail.neis:
                return False
            tail = tail.neis[ch]
        return True

# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)