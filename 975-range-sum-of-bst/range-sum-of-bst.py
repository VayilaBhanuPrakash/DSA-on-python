# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        
        def dfs(root):
            nonlocal res
            if not root:
                return    
            if root.val >= low and root.val <= high:
                res += root.val
            
            dfs(root.left)
            dfs(root.right)
        
        res = 0
        dfs(root)
        return res

        