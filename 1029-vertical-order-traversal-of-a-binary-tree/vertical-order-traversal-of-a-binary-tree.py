# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        res = []

        def dfs(root, row, col):
            if not root:
                return
            
            res.append([col, row, root.val])
            dfs(root.left, row + 1, col - 1)
            dfs(root.right, row + 1, col + 1)   

        dfs(root, 0, 0)

        res.sort()
        ans = []
        for i in range(len(res)):
            if not ans:
                ans.append([res[i][-1]])
            else:
                if res[i][0] == res[i - 1][0]:
                    ans[-1].append(res[i][-1])
                else:
                    ans.append([res[i][-1]])
        return ans
        