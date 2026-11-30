# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        maxx = float('-inf')
        res = 0
        level = 0
        queue = deque([root])
        while queue:
            size = len(queue)
            summ = 0
            level += 1
            for i in range(size):
                node = queue.popleft()
                summ += node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if summ > maxx:
                maxx = summ
                res = level
            elif summ == maxx:
                maxx = summ 
                res = min(res,level)
            
        return res
        