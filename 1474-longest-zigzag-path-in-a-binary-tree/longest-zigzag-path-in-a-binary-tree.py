# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:

        def dfs(root, dir, length):
            nonlocal maxx
            if not root:
                return
            
            maxx = max(maxx, length)
            dfs(root.left, 0, length + 1 if dir == 1 else 1)
            dfs(root.right, 1, length + 1 if dir == 0 else 1)

        
        maxx = 0
        dfs(root.left, 0, 1)
        dfs(root.right, 1, 1)

        return maxx
        

        



        