# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        isit = True

        def getHeight(node):
            nonlocal isit
            if node is None:
                return 0
            result = getHeight(node.left) - getHeight(node.right)
            if abs(result) > 1:
                isit = False
            
            return 1 + max(getHeight(node.left), getHeight(node.right))
        getHeight(root)
        return isit
        