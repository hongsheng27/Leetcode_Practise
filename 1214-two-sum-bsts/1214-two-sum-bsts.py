# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def twoSumBSTs(self, root1: TreeNode | None, root2: TreeNode | None, target: int) -> bool:
        targets = set()
        def getNeeded(node):
            if not node: return
            targets.add(target - node.val)
            getNeeded(node.left)
            getNeeded(node.right)
        getNeeded(root1)
        
        def dfs(node):
            if not node: return False
            if node.val in targets: return True

            return (dfs(node.right) or
                    dfs(node.left))
        return dfs(root2)