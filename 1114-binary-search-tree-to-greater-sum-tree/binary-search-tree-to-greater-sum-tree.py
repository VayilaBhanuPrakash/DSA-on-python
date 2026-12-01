# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstToGst(self, root: TreeNode | None) -> TreeNode | None:
        
        def dfs(root):
            nonlocal summ
            if not root:
                return
            
            dfs(root.right)
            summ += root.val
            root.val = summ 
            dfs(root.left)
            
        summ = 0
        dfs(root)
        return root





        