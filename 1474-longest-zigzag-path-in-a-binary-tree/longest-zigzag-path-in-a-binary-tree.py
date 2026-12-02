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
            left = dfs(root.left, 0, 1 if dir == 0 else length + 1)
            right = dfs(root.right, 1, 1 if dir == 1 else length + 1 )

        
        maxx = 0
        dfs(root, 0, 0)
        dfs(root, 1, 0)

        return maxx
        

        



        