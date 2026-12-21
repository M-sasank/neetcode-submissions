# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def swap(ptr):
            if ptr == None:
                return ptr

            swap(ptr.left)
            swap(ptr.right)
            
            ptr.left,ptr.right = ptr.right,ptr.left
        swap(root)
        return root
        