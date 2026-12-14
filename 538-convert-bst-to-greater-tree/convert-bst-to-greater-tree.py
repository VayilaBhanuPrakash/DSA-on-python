# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:

        def dfs(root):
            nonlocal summ
            if not root:
                return
            right = dfs(root.right)
            summ += root.val
            root.val = summ
            left = dfs(root.left)
            
        summ = 0
        dfs(root)
        return root

        