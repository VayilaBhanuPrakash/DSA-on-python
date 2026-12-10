# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def verticalTraversal(self, root: TreeNode | None) -> list[list[int]]:
        res = []

        queue = deque([[root, 0, 0]])

        while queue:
            size = len(queue)
            for i in range(size):
                node, row, col = queue.popleft()
                res.append([col, row, node.val])

                if node.left:
                    queue.append([node.left, row + 1, col - 1])
                if node.right:
                    queue.append([node.right, row + 1, col + 1])
        
        res.sort()
        ans = [[res[0][-1]]]
        for i in range(1, len(res)):
            if res[i - 1][0] == res[i][0]:
                ans[-1].append(res[i][-1])
            else:
                ans.append([res[i][-1]])
            

        return ans

        
        