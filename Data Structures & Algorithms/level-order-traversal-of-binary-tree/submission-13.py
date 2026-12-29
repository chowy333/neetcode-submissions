# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque, defaultdict
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        l = 0
        res = defaultdict(list)

        q = deque()
        q.append([root,l])

        while q: 
            r, l = q.popleft()
            res[l].append(r.val) 
            l += 1
            if r.left:  
                q.append([r.left, l])
            if r.right: 
                q.append([r.right,l])
        
        return list(res.values())