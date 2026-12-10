# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def checkSame(nodeP, nodeQ):
            if nodeP is None and nodeQ is None:
                return True

            if nodeP is None or nodeQ is None:
                return False

            if nodeP.val != nodeQ.val:
                return False

            return (checkSame(nodeP.left, nodeQ.left) and
                    checkSame(nodeP.right, nodeQ.right))

        return checkSame(p, q)