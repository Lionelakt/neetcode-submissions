from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        lvlorder = []
        if root is None:
            return []
        
        queue = deque([root])

        while queue:
            k = len(queue)
            lvlorder.append([elt.val for elt in queue])
            for _ in range(k):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return lvlorder
                
            

            
            

        