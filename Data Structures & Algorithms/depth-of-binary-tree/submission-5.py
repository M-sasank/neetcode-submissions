# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.level = 0

    def maxDepth(self, root: Optional[TreeNode], level = 1) -> int:
        # post-order where children tell their depth
        # if root is None:
        #     return 0
        # l = self.maxDepth(root.left)
        # r = self.maxDepth(root.right)
        # return max(l,r) + 1

        # pre-order attempt where we pass down as params
        if root is None:
            return 0
        if level > self.level:
            self.level = level
        if root.left:
            self.maxDepth(root.left, level + 1)
        if root.right:
            self.maxDepth(root.right, level + 1)
        return self.level
