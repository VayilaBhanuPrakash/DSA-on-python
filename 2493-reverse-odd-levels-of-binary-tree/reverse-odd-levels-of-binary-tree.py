# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        level = 0
        queue = deque([root])

        while queue:
            size = len(queue)
            temp = queue.copy()
            for _ in range(size):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if level % 2:
                i = 0
                j = len(temp) - 1
                while i < j:
                    t = temp[i].val 
                    temp[i].val = temp[j].val
                    temp[j].val = t
                    i += 1
                    j -= 1 
            level += 1
        return root
        