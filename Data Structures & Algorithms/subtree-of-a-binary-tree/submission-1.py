# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root_: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def dfs(p,q):
            if (not p) and (not q):
                return True
            if (p and not q) or (q and not p) or p.val != q.val:
                return False
            return dfs(p.left, q.left) and dfs(p.right, q.right)
        self.subRoot = subRoot
        def dfs2(root):
            if (root is None):
                if self.subRoot is None:
                    return True
                return False
            if dfs(root, self.subRoot):
                return True
            
            return dfs2(root.left) or dfs2(root.right) 
        
        return dfs2(root)

        