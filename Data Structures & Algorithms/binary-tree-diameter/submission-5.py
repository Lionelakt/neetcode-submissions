# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree_topdowniteratif_ON2(self, root: Optional[TreeNode]) -> int:
        # idea: a longest path in a binary tree always go from a node with kid to a node
        # with no kid (leaf to leaf) : otherwise we could always have a longer path.
        # we are going to use this property
        # we're starting from each node of treeas a root, run a dfs on his childrenand sum the max depths
        # of the children (+2 to count for the edges of the first generation) 
        def maxdepth(node):
            if node is None:
                return 0
            max_depth = 1
            stack = [(node, max_depth)]
            
            while stack:
                visit, depth = stack.pop()
                if visit.left:
                    stack.append((visit.left,depth+1))
                    max_depth = max(max_depth,depth+1)
                if visit.right:
                    stack.append((visit.right,depth+1))
                    max_depth = max(max_depth,depth+1)
            return max_depth
        
        diameter = 0
        if root is None:
            return diameter
        
        stack = [root]

        while stack:
            node = stack.pop()
            d = 0
            if node.left:
                dg = (maxdepth(node.left) - 1)
                d = d + dg + 1
                stack.append(node.left)
                
            if node.right:
                dr = (maxdepth(node.right) - 1)
                d = d + dr + 1
                stack.append(node.right)

            diameter = max(diameter, d)
        return diameter
            
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #bottom up recursif
        self.diameter = 0
        def dfs(node):
            if not node:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            self.diameter = max(self.diameter, left+right)
            return 1 + max(left, right)
        max_depth = dfs(root)
        return self.diameter


            
























































































































        