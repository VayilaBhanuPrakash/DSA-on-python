# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def reverseOddLevels(self, root: TreeNode | None) -> TreeNode | None:
        level = True
        queue = deque([root])

        while queue:
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            if level:
                i = 0
                j = len(queue) - 1
                while i < j:
                    queue[i].val, queue[j].val = queue[j].val, queue[i].val
                    i += 1
                    j -= 1 
            level = not level
        return root
        