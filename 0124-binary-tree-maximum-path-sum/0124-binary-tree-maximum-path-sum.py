# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        # skip child neg
        # if all positive, return 
        # if total < child: res = max(res, child)
        def dfs(node):
            if not node: return 0, float('-inf') # edge, total 
            leftEdge, leftTotal = dfs(node.left)
            rightEdge, rightTotal = dfs(node.right)

            total = node.val + leftEdge + rightEdge
            
            return max(0, node.val + max(leftEdge, rightEdge)), max(total, leftTotal,rightTotal)
            

            return total
        return dfs(root)[1]
        