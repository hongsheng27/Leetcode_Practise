# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countUnivalSubtrees(self, root: TreeNode | None) -> int:
        res = 0
        def dfs(node):
            nonlocal res
            if not node: return None

            left = dfs(node.left)
            right = dfs(node.right)
            
            if (left == False or right == False or 
                left != None and node.val != node.left.val or 
                right != None and node.val != node.right.val):
                return False
        
            res += 1
            return True
            
        dfs(root)
        return res

