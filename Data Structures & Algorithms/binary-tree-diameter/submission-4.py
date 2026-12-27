# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # at every node calculate it's left depth 
        # and right depth(from the max depth problem)
        # see if that's the max and update
        maxx = float('-inf') # min value for first update
        def calc(ptr):
            nonlocal maxx
            if ptr is None:
                return 0
            l = calc(ptr.left)
            r = calc(ptr.right)
            if maxx < l + r:
                maxx = l + r
            return max(l,r) + 1 # return depth so taht iterations and depths are correct
        calc(root)
        return maxx