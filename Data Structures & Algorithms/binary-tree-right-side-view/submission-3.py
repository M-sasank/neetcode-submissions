# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = {}
        queue = deque([(root,0)])
        if root == None:
            return []
        while queue:
            temp = queue.popleft()
            ptr, level = temp[0], temp[1]
            if ptr.left != None:
                queue.append((ptr.left,level+1))
            if ptr.right != None:
                queue.append((ptr.right,level+1))
            res[level] = ptr.val # here overwrite latest cuz BFS always left -> right in level. final is always right side view
        return list(res.values()) 