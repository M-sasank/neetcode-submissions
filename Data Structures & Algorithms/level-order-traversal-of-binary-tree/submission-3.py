# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # I'll just do the graph way
        queue = deque([(root,0)])
        res = {}
        if not root:
            return []
        while queue:
            temp = queue.popleft()
            ptr, level = temp[0],temp[1]
            if ptr.left is not None:
                queue.append((ptr.left, level+1))
            if ptr.right is not None:
                queue.append((ptr.right,level+1))
            if level not in res:
                res[level] = [ptr.val]
            else:
                res[level].append(ptr.val)
        return list(res.values())