# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if not list1 and not list2: return None
        list1Val = list1.val if list1 else float('inf') 
        list2Val = list2.val if list2 else float('inf') 
        
        newHead = None
        if list1Val <= list2Val:
            newHead = list1
            if list1: list1 = list1.next
        else:
            newHead = list2
            if list2: list2 = list2.next
        newHead.next = self.mergeTwoLists(list1, list2)
        return newHead

