# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode],mi = float('-inf'), ma = float('inf')) -> bool:
        # key: every node has a max or min that it needs to obey. 
        if root is None:
            return True
        if not (mi < root.val < ma):
            return False
        return self.isValidBST(root.left,mi=mi,ma=root.val) and self.isValidBST(root.right,mi=root.val,ma=ma)
