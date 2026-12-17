# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root: return []
        res = []
        q = deque([root])
        isOdd = False
        while q:
            level = [node.val for node in q]
            ans = level if not isOdd else level[::-1]
            res.append(ans)
            isOdd = not isOdd
            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return res