# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: TreeNode | None) -> int:

        def dfs(root):
            nonlocal maxSum
            if not root:
                return [1, float('inf'), float('-inf'), 0]

            left = dfs(root.left)
            right = dfs(root.right)

            if left[0] and right[0] and (root.val > left[2] and root.val < right[1]):
                summ = root.val + left[3] + right[3]
                maxSum= max(maxSum, summ)
                minn = min(left[1], root.val)
                maxx = max(right[2], root.val)

                return [1, minn, maxx, summ]
            return [0, 0, 0, 0]
        
        maxSum= 0
        dfs(root)
        return maxSum
        
        