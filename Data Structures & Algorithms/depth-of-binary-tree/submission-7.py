# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepthBFS(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        depth = 0
        queue = deque([root])
        
        while queue:
            n = len(queue)
            depth += 1
            for _ in range(n):
                node = queue.popleft()
                node.left, node.right = node.right, node.left
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return depth

    def maxDepthDFS(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return 1 + max(self.maxDepthDFS(root.left), self.maxDepthDFS(root.right))

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        max_depth = 0
        if root is None:
            return max_depth
        max_depth = 1
        stack = [(root, max_depth)]

        while stack:
            node, d = stack.pop()
            if node.left is not None:
                dl = d + 1
                stack.append((node.left, dl))
                max_depth = max(dl, max_depth)
            if node.right is not None:
                dr = d + 1
                stack.append((node.right, dr))
                max_depth = max(dr, max_depth)
        return max_depth
            





    def maxDepth_(self, root: Optional[TreeNode]) -> int:
        max_depth = 0
        if not root:
            return depth
        #visited = set() pas utile pour les arbres car pas boucles; utiles pour les graphes orientés ou pas
        stack = [(root, 0)]
        while stack:
            node, d = stack.pop()
            depth = max(max_depth,d)
            if node.left:
                stack.append(node.left, d+1)
            if node.right:
                stack.append(node.right, d+1)
        return max_depth
            


        
        