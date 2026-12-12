# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        values = []

        def inorder(root):
            if not root:
                return
            
            inorder(root.left)
            values.append(root.val)
            inorder(root.right)
        inorder(root)

        left = 0
        right = len(values) - 1
        while left < right:
            if values[left] + values[right] == k:
                return True
            elif values[left] + values[right] < k:
                left += 1
            else:
                right -= 1
        return False
        