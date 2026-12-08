# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def calculateMax(curr, result):
            if curr is None:
                return result
            
            result += 1
            return max(calculateMax(curr.left, result), calculateMax(curr.right, result))
        return calculateMax(root, 0)
        