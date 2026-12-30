# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        parent_map = {}
        def descent(node, parent_map):
            if node is None:
                return None
            
            if node.left:
                parent_map[node.left] = node
            if node.right:
                parent_map[node.right] = node
            
            descent(node.left, parent_map)
            descent(node.right, parent_map)

        descent(root, parent_map)

        def ascent(node, ancestors=set()):
            ancestors.add(node)
            if node not in parent_map:
                return ancestors
            return ascent(parent_map[node], ancestors)
        p_ancestors = ascent(node=p)

        node = q
        if node in p_ancestors:
            return node
        while node not in p_ancestors:
            node = parent_map[node]
        return node



                    
        

            
        
        




        
            

        