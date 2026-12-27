# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.result = False   
    def sameTree(self, root, subRoot: Optional[TreeNoed]) -> bool:
        if (root is None and subRoot is not None) or (root is not None and subRoot is None):
            return False
        if root is None and subRoot is None:
            return True
        if root.val != subRoot.val: ##
 
            return False
        a = self.sameTree(root.left, subRoot.left)
        b = self.sameTree(root.right,subRoot.right)
        return a and b

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # key: for every node run sameTree function in prev problem
        # O(m*n) n is subroot nodes and m is bigger trees nodes
        if root is None:
            return 
        self.isSubtree(root.left,subRoot)
        self.isSubtree(root.right,subRoot)
        x = self.sameTree(root,subRoot)
        self.result = self.result or x
        print(root.val, x)
        return self.result