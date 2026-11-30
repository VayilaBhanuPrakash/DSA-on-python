# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        def dfs(root,maxx):
            nonlocal count
            if not root:
                return
            
            if root.val >= maxx:
                #print(root.val)
                count += 1
                maxx = root.val
            dfs(root.left, maxx)
            dfs(root.right, maxx)
            return 


        maxx = float('-inf')
        count = 0
        dfs(root,maxx)
        return count
        