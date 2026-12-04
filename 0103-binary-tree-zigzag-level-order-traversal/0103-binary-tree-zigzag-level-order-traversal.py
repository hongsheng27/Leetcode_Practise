# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root: return []
        q = deque([root])
        leftToRight = True
        res = []
        while q:
            ans = [c.val for c in q]
            res.append(ans if leftToRight else ans[::-1])
            for _ in range(len(q)):
                elem = q.popleft()
                if elem.left: q.append(elem.left)
                if elem.right: q.append(elem.right)
            leftToRight = not leftToRight
        return res

