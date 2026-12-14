# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        def build(preorder, upperbound):
            nonlocal start
            if start == n or preorder[start] > upperbound:
                return None
            root = TreeNode(preorder[start])
            start += 1
            root.left = build(preorder, root.val)
            root.right = build(preorder, upperbound)
            return root
        
        start = 0
        n = len(preorder)
        return build(preorder, float('inf'))
        