# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        queue = deque([(root, 0)])
        res = {}
        if root is None:
            return []
        while queue:
            temp= queue.popleft()
            ptr,level = temp[0],temp[1]
            if ptr.left:
                queue.append((ptr.left,level+1))
            if ptr.right:
                queue.append((ptr.right, level + 1))
            res[level] =  ptr.val
        return list(res.values())