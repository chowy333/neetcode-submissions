# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        indices = {val:idx for idx, val in enumerate(inorder)}

        pre_idx = 0

        def dfs(p, I):
            
            if p > I:
                return
            nonlocal pre_idx 
            
            root = TreeNode(preorder[pre_idx])
            pre_idx += 1
            mid = indices[root.val]
            root.left = dfs(p, mid-1) 
            root.right = dfs(mid+1, I)
            return root
        
        return dfs(0, len(inorder)-1)



        #if not preorder or not inorder:
        #    return None

        #root = TreeNode(preorder[0])
        #mid = inorder.index(preorder[0])
        #root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])
        #root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])
        #return root