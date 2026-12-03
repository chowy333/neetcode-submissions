# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices = {val: index for index, val in enumerate(inorder)}

        pre_index = 0

        def dfs(pre, I): #pre order index, I: inorder index 
            
            nonlocal pre_index

            if pre > I:
                return
            
            root_val = preorder[pre_index]
            root = TreeNode(root_val)
            pre_index += 1
            mid = indices[root_val]
            root.left = dfs(pre, mid-1)
            root.right = dfs(mid+1, I)
        
            return root
        
        return dfs(0, len(inorder)-1)

        







        #if not preorder or not inorder:
        #    return None
#
        #root = TreeNode(preorder[0])
        #mid = inorder.index(preorder[0])
        #root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])
        #root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])
        #return root