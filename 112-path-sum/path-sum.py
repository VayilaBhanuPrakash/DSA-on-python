# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False
        
        def dfs(root,summ):
            if not root:
                return False
            summ += root.val
            if not root.left and not root.right:
                if summ == targetSum:
                    return True
                return False
            
            #print(root.val,summ)
            return dfs(root.left, summ) or dfs(root.right, summ)

        return dfs(root,0)
        