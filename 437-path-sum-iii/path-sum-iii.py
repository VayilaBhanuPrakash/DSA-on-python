# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        def dfs(root, h, summ):
            nonlocal count
            if not root:
                return 

            summ = summ + root.val
            if summ - targetSum in h:
                count += h[summ - targetSum]
            h[summ] = h.get(summ, 0) + 1

            if root.left:
                dfs(root.left, h.copy(), summ)
            if root.right:
                dfs(root.right, h.copy(), summ)
                
            summ -= root.val
            h[summ] = h.get(summ, 0) - 1

        count = 0
        dfs(root, {0 : 1}, 0)
        return count
        