# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        maxx = float('-inf')
        def func(root):
            nonlocal maxx
            if root == None:
                return 0
            print(root.val)
            l = func(root.left)
            r = func(root.right)
            if maxx < l+r:
                 maxx = l+r
            return max(l,r)+1
        func(root)
        return maxx