# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.result = False

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if (q is None and p is not None) or (q is not None and p is None ):
            return False
        if q is None and p is None:
            return True
        if q.val is not p.val:
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right ,q.right)
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # key for each node check if it's matching the subtree
        # o(m*n) which is fine
        if root is None:
            return False
        print(f"at {root.val}")
        if self.isSameTree(root, subRoot):
            print(f"root matched")
            return True
        a = self.isSubtree(root.left, subRoot)
        b = self.isSubtree(root.right, subRoot)
        return a or b