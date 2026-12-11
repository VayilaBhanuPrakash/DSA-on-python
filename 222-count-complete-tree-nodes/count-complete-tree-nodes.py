# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        def level(root):
            level = 0
            while root:
                root = root.left
                level += 1
            return level
        
        count =  0
        while root:
            left = level(root.left) + 1
            right = level(root.right) + 1
            if left == right:
                root = root.right
                count += (2 ** right) // 2
            if left > right:
                count += (2 ** right) // 2
                root = root.left

        return count
        