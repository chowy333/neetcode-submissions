# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        if not root:
            return []

        q = deque()
        q.append(root)  
        res = []

        while q:
            level = []
            size = len(q)

            for i in range(size):
                r = q.popleft()
                if r.left:
                    q.append(r.left)
                if r.right: 
                    q.append(r.right)

                level.append(r.val)

            res.append(level)
        
        return res
