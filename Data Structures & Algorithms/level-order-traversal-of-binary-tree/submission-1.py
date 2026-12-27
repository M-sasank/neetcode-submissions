# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # definetly not recursion as it's a DFS. recursion is just a stack in bg
        # if you treat this as a graph, we need to use queue.
        if root is None:
            return []
        from collections import deque 
        res, seen = {}, deque([(root,0)])
        # ptr = root
        while seen:
            x = seen.popleft()
            ptr,level = x[0], x[1]
            if ptr.left is not None:
                seen.append((ptr.left,level+1))
            if ptr.right is not None:
                seen.append((ptr.right,level+1))
            if level in res:
                res[level].append(ptr.val)
            else:
                res[level] = [ptr.val]
        # print(res)
        answer = []
        for i in res.values():
            answer.append(i)
        return answer