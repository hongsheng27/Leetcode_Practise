# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        cur = head
        for _ in range(k):
            if not cur: return head
            cur = cur.next

        rest = self.reverseKGroup(cur, k)
        # reverse
        prev = rest
        cur = head
        for _ in range(k):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
            
        head.next = rest
        return prev
        
        
