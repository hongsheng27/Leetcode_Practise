class ListNode:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None
class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {} # key: Node
        self.head, self.tail = ListNode(), ListNode()

        self.head.next = self.tail
        self.tail.prev = self.head
    def delete(self, node):
        before = node.prev
        after = node.next

        before.next = after
        after.prev = before

    def moveToTail(self, node):
        before = self.tail.prev
        node.next = self.tail
        node.prev = before
        before.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            self.delete(node)
            self.moveToTail(node)
            return node.value
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.value = value
            self.delete(node)
            self.moveToTail(node)
        else:
            if len(self.map) >= self.capacity:
                lru = self.head.next
                self.delete(lru)
                del self.map[lru.key]

            node = ListNode(key, value)
            self.moveToTail(node)
            self.map[key] = node
        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)