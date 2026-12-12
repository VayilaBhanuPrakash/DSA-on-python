# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        h = {}
        for i in range(len(inorder)):
            h[inorder[i]] = i
        
        def buildTree(preorder, inorder, left, right):
            nonlocal pre_index
            if left > right:
                return None
            node = TreeNode(preorder[pre_index])
            pre_index += 1
            in_index = h[node.val]
            node.left = buildTree(preorder, inorder, left, in_index - 1)
            node.right = buildTree(preorder, inorder, in_index + 1, right)
            return node 
            
        
        pre_index = 0
        return buildTree(preorder, inorder, 0, len(inorder) - 1)
        