# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        def goodNode(node, min_val=None):
            if min_val is None:
                min_val = float('-inf')
            if node is None:
                return None
            if node.val >= min_val:
                self.count += 1
                min_val = node.val

            goodNode(node.left, min_val)
            goodNode(node.right, min_val)
        goodNode(root)
        return self.count


