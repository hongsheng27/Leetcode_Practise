# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        def dfs(node, path):
            if not node: return []
            path.append(str(node.val))
            if not node.left and not node.right: 
                ans = [path.copy()]
                path.pop()
                return ans
            left = dfs(node.left, path)
            right = dfs(node.right, path)
            path.pop()
            return left + right
        paths = dfs(root, [])
        total = 0
        print(paths)
        for path in paths:
            total += int("".join(path), 2)
        return total
