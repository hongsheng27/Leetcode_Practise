class Node():
    def __init__(self, key = None, val = None):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
class LRUCache:
    # head - 1 - 3 - tail
    def __init__(self, capacity: int):
        self.head = Node()
        self.tail = Node()
        self.capacity = capacity
        self.length = 0
        self.map = {} # key: Node

        self.head.next = self.tail
        self.tail.prev = self.head
    def delete(self, node):
        previous = node.prev
        nxt = node.next
        previous.next = nxt
        nxt.prev = previous

    def moveToTail(self, node):
        previous = self.tail.prev
        node.next = self.tail
        node.prev = previous
        previous.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            self.delete(node)
            self.moveToTail(node)
            return self.map[key].val
        return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self.map[key].val = value
            self.delete(self.map[key])
            self.moveToTail(self.map[key])
        else:
            if self.length == self.capacity:
                first = self.head.next
                self.delete(first)
                del self.map[first.key]
                self.length -= 1

            node = Node(key, value)
            self.moveToTail(node)
            self.map[key] = node
            self.length += 1
            
            


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)