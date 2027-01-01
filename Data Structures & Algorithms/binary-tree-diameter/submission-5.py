# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.res = float('-inf')
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # key: at every node compute left and right and see if that is max
        def wrap(root) -> int:
            if root is None:
                return 0
            l = wrap(root.left)
            r = wrap(root.right)
            if (l + r) > self.res:
                self.res = l + r
            return max(l,r)+1
        wrap(root)
        return self.res