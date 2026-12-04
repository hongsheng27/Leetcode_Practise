# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def dfs(node):
            if not node: return (-1, 0) # depth, diameter

            leftDepth, leftDiameter = dfs(node.left)
            rightDepth, rightDiameter = dfs(node.right)
           
            return 1 + max(leftDepth, rightDepth), max(leftDiameter, rightDiameter, 1 + leftDepth + 1 + rightDepth)
            
        return dfs(root)[1]