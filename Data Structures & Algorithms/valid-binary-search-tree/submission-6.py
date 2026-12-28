# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.x = True
    def isValidBST(self, root: Optional[TreeNode],mi: int=-1000000001, ma:int=1000000001) -> bool:
        if root is None:
            return True
        # print(ma,"<", root.val, ">", mi,)
        if root.left is not None and root.left.val >= root.val:
            return False
        if root.right is not None and root.right.val <= root.val:
            return False
        a = self.isValidBST(root.left,mi = mi,ma=root.val)
        b = self.isValidBST(root.right,mi=root.val, ma=ma)
        self.x = a and b and self.x and True if ((root.val>mi) and (root.val<ma)) else False
        
        return self.x
