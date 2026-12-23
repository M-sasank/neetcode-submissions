# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, ptr: Optional[TreeNode]) -> Optional[TreeNode]:
        # for one single node, we need to swap it's children
        # def swap(ptr: Optional[TreeNode]):
        if ptr == None:
            return ptr
        self.invertTree(ptr.left)
        self.invertTree(ptr.right)
        ptr.left,ptr.right = ptr.right,ptr.left
        return ptr