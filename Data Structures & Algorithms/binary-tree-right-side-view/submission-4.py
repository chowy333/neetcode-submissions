# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        res = []

        if not root:
            return res

        l = 0
        q = deque()
        q.append([root, l])
        
        while q:
            r, l = q.popleft()
            if not q or l != q[0][1]:
                res.append(r.val)
            l += 1
            if r.left:
                q.append([r.left,l])
            if r.right:
                q.append([r.right,l])
        
        return res