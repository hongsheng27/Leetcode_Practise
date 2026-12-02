# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        def recursion(node):
            # base case
            if not node: return None
            if not node.next: return node

            root = node.next
            nxt = root.next
            root.next = node
            node.next = recursion(nxt)
        
            return root
        return recursion(head)