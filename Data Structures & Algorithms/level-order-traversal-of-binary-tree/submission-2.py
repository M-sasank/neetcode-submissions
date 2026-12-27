# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # let me just do graph way.
        if root is None:
            return []
        from collections import deque 
        res, queue = {}, deque([(root,0)])
        # ptr = root
        while queue:
            x = queue.popleft()
            ptr,level = x[0], x[1]
            if ptr.left is not None:
                queue.append((ptr.left,level+1))
            if ptr.right is not None:
                queue.append((ptr.right,level+1))
            if level in res:
                res[level].append(ptr.val)
            else:
                res[level] = [ptr.val]
        return list(res.values())