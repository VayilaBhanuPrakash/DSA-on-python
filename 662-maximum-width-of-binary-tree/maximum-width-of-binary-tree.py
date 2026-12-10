# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        max_width = 0

        queue = deque([[root, 0]])

        while queue:
            size = len(queue)
            first_index = queue[0][1]
            last_index = queue[-1][1]

            max_width = max(max_width, last_index - first_index + 1)
            
            for i in range(size):
                node, index = queue.popleft()

                if node.left:
                    queue.append([node.left, index * 2 + 1])
                if node.right:
                    queue.append([node.right, index * 2 + 2])

        
        return max_width
        