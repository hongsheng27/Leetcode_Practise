# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node: return -1, -1 # depth, diameter
            leftEdge, leftDiamter = dfs(node.left)
            rightEdge, rightDiamter = dfs(node.right)

            return 1 + max(leftEdge, rightEdge), max(1 + leftEdge + 1 + rightEdge, leftDiamter, rightDiamter)
            
        return dfs(root)[1]