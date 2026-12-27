# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.res = True

    def checkDiff(self, ptr: Optional[TreeNode]) -> bool:
        if ptr is None:
            return 0
        l = self.checkDiff(ptr.left)
        r = self.checkDiff(ptr.right)
        if abs(l-r)>1:
            self.res = False
        return max(l,r) + 1

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # key: abs(left - right) is always less than 1 for every node
        # we get l and r from max depth problem
        _ = self.checkDiff(root)
        return self.res
