# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res = []

        def dfs(root, path, summ):
            if not root:
                return
            path = path.copy()
            path.append(root.val)
            summ += root.val
            if not root.left and not root.right:
                if summ == targetSum:
                    res.append(path)
                
            dfs(root.left, path, summ)
            dfs(root.right, path, summ)
        dfs(root, [], 0)
        return res
            

        