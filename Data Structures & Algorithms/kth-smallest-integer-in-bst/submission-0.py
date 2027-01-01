# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.res = []
    
    def wrap(self, root, k):
        if root is None:
            return 0
        self.wrap(root.left,k)
        self.res.append(root.val)
        self.wrap(root.right,k)
        return 1
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.wrap(root,k)
        print(self.res)
        return self.res[k-1]