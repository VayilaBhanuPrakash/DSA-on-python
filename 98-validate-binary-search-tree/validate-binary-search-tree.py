# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        val = float('-inf')
        res = True
        def inorder(root):
            nonlocal val
            nonlocal res
            if not root:
                return
            
            inorder(root.left)
            if root.val  <= val:
                res = False
            val = root.val
            inorder(root.right)
        inorder(root)
        return res