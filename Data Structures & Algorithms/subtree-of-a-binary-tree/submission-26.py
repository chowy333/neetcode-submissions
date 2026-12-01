# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root and subRoot:
            return False
        if not subRoot:
            return True
        
        if self.same_tree(root,subRoot):
            return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def same_tree(self, r, subr):
        if not r and not subr:
            return True 
        elif not r and subr:
            return False
        elif r and not subr:
            return False
        else:
            pass
        
        if r.val != subr.val:
            return False
        return self.same_tree(r.left, subr.left) and self.same_tree(r.right,subr.right)
    
