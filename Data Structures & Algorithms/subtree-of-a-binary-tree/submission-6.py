# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None and subRoot is None:
            return True
        elif root is None and subRoot:
            return False
        elif root and subRoot is None:
            return False


        def checkSame(node, subNode):
            if node is None and subNode is None:
                return True
            elif node is None or subNode is None:
                return False

            else:
                if node.val != subNode.val:
                    return False
                else:
                    left = checkSame(node.left, subNode.left)
                    right = checkSame(node.right, subNode.right)
                    return left and right

        return (
    checkSame(root, subRoot)
    or self.isSubtree(root.left, subRoot)
    or self.isSubtree(root.right, subRoot)
)