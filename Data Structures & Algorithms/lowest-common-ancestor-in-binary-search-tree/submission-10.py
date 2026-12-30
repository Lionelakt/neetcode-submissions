# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        curr = root
        while curr:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            
            else:
                return curr
"""
        parent_map = {}
        def descent(node, parent_map=None):
            if parent_map is None:
                parent_map = {}
            if node is None:
                return parent_map
            if node.left:
                parent_map[node.left] = node
            if node.right:
                parent_map[node.right] = node
            descent(node.left)
            descent(node.right)

        parent_map = descent(root)

        def ascent(node, ancestors=None):
            if ancestors is None:
                ancestors = set()
            ancestors.add(node)
            if node not in parent_map:
                return ancestors
            return ascent(parent_map[node], ancestors)
        p_ancestors = ascent(node=p)

        node = q

        while node not in p_ancestors:
            node = parent_map[node]
        return node
"""


                    
        

            
        
        




        
            

        