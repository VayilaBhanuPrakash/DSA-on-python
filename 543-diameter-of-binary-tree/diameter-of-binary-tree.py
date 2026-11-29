# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def height(root):
            if not root:
                return 0
            queue = deque([root])
            h = 0
            while queue:
                size = len(queue)
                for i in range(size):
                    node = queue.popleft()

                    if node.left:
                        queue.append(node.left)
                    if node.right:
                        queue.append(node.right)
                h += 1
            return h
        
        diameter = 0
        queue = deque([root])

        while queue:
            node = queue.popleft()

            left = height(node.left)
            right = height(node.right)

            diameter = max(diameter, left + right)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return diameter
        