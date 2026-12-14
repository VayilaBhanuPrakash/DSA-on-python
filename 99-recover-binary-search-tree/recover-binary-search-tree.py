# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        first = None
        second = None
        prev = TreeNode(float('-inf'))

        def inorder(root):
            nonlocal first
            nonlocal second
            nonlocal prev
            if not root:
                return
            inorder(root.left)
            if root.val < prev.val:
                if not first:
                    first = prev
                second = root
            prev = root
            inorder(root.right)
        inorder(root)
        first.val, second.val = second.val, first.val
            

        
        

        
        

        