# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.first = None
        self.second = None
        self.prev = TreeNode(float('-inf'))
    def recoverTree(self, root: TreeNode | None) -> None:

        def inorder(root):
            if not root:
                return
            inorder(root.left)
            if root.val < self.prev.val:
                if not self.first:
                    self.first = self.prev
                self.second = root
            self.prev = root
            inorder(root.right)
        inorder(root)
        self.first.val, self.second.val = self.second.val, self.first.val
            

        
        

        
        

        