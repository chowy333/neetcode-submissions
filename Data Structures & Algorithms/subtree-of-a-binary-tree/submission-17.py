# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        ## find the subroot in the tree

        ## check every value is the same

        q = deque()
        q.append(root)

        while q:
            a = q.popleft()
            
            if a.left:
                q.append(a.left)

            if a.right:
                q.append(a.right)


            if a.val == subRoot.val:
                if self.is_same(a,subRoot):
                    return True

            
        return False

    def is_same(self, r, sR):
        if not r and not sR:
            return True
        
        if not r or not sR:
            return False

        if r.val != sR.val:
            return False
        
        left = self.is_same(r.left, sR.left)
        right = self.is_same(r.right, sR.right)
        
        return left and right