# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        h = {}
        for i in range(len(inorder)):
            h[inorder[i]] = i
        
        def build(postorder, inorder, left, right):
            nonlocal post_index
            if left > right:
                return None
            
            node = TreeNode(postorder[post_index])
            post_index -= 1
            in_index = h[node.val]
            node.right = build(postorder, inorder, in_index + 1, right)
            node.left = build(postorder, inorder, left, in_index - 1)
            return node

        post_index = len(postorder) - 1
        return build(postorder, inorder, 0, len(inorder) - 1)
            
        