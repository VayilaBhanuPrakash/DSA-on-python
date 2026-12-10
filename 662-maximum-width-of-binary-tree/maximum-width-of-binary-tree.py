# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        indexes = []
        max_width = 0
        def dfs(root, level, index):
            nonlocal max_width
            if not root:
                return
            
            if level == len(indexes):
                indexes.append(index)
                
            max_width = max(max_width, index - indexes[level] + 1)
            
            dfs(root.left, level + 1, index * 2 + 1)
            dfs(root.right, level + 1, index * 2 + 2)
            
        dfs(root, 0, 0)

        return max_width
        