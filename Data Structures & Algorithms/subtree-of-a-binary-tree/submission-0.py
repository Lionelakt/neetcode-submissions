# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(p,q):
            if (not p) and (not q):
                return True
            if ((not p) and q) or ((not q) and p) or p.val != q.val:
                return False
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)

        def dfs(node, subRoot):

            if not node:
                if not subRoot:
                    return True
                return False
            
            if isSameTree(node, subRoot):
                return True
            
            return dfs(node.left, subRoot) or dfs(node.right, subRoot)
        return dfs(root, subRoot)
