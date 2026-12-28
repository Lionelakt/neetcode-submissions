# Definition for a binary tree node.
from collections import deque
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# So a binary tree is a classical tree (nodes with children and parents, and eventually leafs)
# with the singularity that a parent node has only two children, and in a generation, nodes are usually sorted in ascending order

class Solution:
    def invertTree_(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        
        queue = deque([root])

        while queue:
            node = queue.popleft()
            node.right, node.left = node.left, node.right
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return root
    def invertTreeBFS(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None
        
        queue = deque([root])

        while queue:
            node = queue.popleft()
            node.right, node.left = node.left, node.right
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return root
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        root.left, root.right = self.invertTreeDFS(root.right), self.invertTreeDFS(root.left)

        return root
















    def invertTreeDFS(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def dfs(node):
            if not node:
                return
            #Pre-order
            node.left, node.right = node.right, node.left

            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return root


            
            
        
        
        
        