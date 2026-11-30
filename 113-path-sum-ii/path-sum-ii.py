# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:

        def dfs(root,summ,path):
            if not root:
                return

            summ += root.val
            path.append(root.val)
    
            if not root.left and not root.right:
                if summ == targetSum:
                    res.append(path.copy())
            
            dfs(root.left, summ, path)
            dfs(root.right, summ, path)
            path.pop()
            return
        res = []
        dfs(root,0,[])
        return res

        