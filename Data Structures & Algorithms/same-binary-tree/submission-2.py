# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (p is None and q is not None) or (p is not None and q is None):
            return False
        # if p == q compares object ids, not the vals or attributes of Nodes
        if p is None and q is None: 
            return True
        if p.val != q.val: 
            return False
        a = self.isSameTree(p.left,q.left)
        b = self.isSameTree(p.right,q.right)
        # print(p.val, q.val, a, b)
        return a and b
        