# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        self.balanced = True
        def dfs(node):
            if node is None:
                return 0
            
            #déséquilibré dès le début 
            if not self.balanced: #artificiel, vide la pile d'appels
                return 0

            left = dfs(node.left)

            #déséquilibré sur un côté
            if not self.balanced:
                return 0

            right = dfs(node.right)

            #déséquilibré
            if abs(right-left) > 1:
                self.balanced = False
                return 0
            
            return 1+max(left,right)
            
        dfs(root)
        return self.balanced



        