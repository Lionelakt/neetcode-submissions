# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.isbalanced = True

        def dfs(node):
            if not node:
                return 0
            
            if not self.isbalanced:
                return False

            depth_left = dfs(node.left)

            if not self.isbalanced:
                return False

            depth_right = dfs(node.right)
            if abs(depth_right - depth_left) > 1:
                self.isbalanced = False
                return False

            if not self.isbalanced:
                return False
            return 1 + max(depth_left, depth_right)
        dfs(root)
        return self.isbalanced
        