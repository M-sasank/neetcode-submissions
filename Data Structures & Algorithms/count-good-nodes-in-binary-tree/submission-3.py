# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.goodNodeCount = 0
    def goodNodes(self, root: TreeNode, hi = float('-inf')) -> int:
        # key is propagate the max value for that node to be a good node in pre-order
        if root is None:
            return 0
        if root.val >= hi:
            hi = root.val
            self.goodNodeCount = self.goodNodeCount +  1
        if root.left:
            self.goodNodes(root.left,hi)
        if root.right:
            self.goodNodes(root.right,hi)
        return self.goodNodeCount