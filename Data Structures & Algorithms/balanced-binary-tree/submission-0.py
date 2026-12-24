# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        b = True
        
        def func(root):
            nonlocal b 
            if root == None:
                return 0
            l = func(root.left)
            r = func(root.right)
            # print(root.val, l, r)
            if abs(l - r) > 1:
                # print("b changed")
                b = False
            return max(l,r) + 1
        func(root)
        return b