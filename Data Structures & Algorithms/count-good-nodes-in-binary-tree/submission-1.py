# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.count = 0
    
    def goodNodes(self, root: TreeNode, lo = float('-inf')) -> int:
        if root == None:
            return 0
        if root.val >= lo:
            lo = root.val
            self.count += 1
        self.goodNodes(root.left, lo)
        self.goodNodes(root.right,lo)
        return self.count