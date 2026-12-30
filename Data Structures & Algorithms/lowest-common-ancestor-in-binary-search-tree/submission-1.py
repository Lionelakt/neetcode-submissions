# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    
        def isAncestor(node, desc):
            if node is None:
                if desc is None:
                    return True
                return False
            if node.val == desc.val:
                return True
            
            return isAncestor(node.left, desc) or isAncestor(node.right, desc)
        
        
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

        def ascent(node, sibling, parent_map):
            if isAncestor(node, sibling) or node not in parent_map:
                return node
            return ascent(parent_map[node], sibling, parent_map)
        

        return ascent(p, q, parent_map)


                    
        

            
        
        




        
            

        