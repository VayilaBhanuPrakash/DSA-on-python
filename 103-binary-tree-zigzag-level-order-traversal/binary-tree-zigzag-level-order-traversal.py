# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []
        level = 0
        def dfs(root,level):
            if not root:
                return
            
            if len(res) == level:
                res.append(deque())
            if level % 2 == 0:
                res[level].append(root.val)
            else:
                res[level].appendleft(root.val)
            
            dfs(root.left, level + 1)
            dfs(root.right, level + 1)


        dfs(root, level)
        result = []
        for dq in res:
            result.append(list(dq))
        
        return result


        