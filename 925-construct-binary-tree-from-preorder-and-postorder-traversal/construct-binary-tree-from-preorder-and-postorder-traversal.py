# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructFromPrePost(self, preorder: list[int], postorder: list[int]) -> TreeNode | None:
        h = {}
        for i in range(len(postorder)):
            h[postorder[i]] = i
        def construct(preorder, postorder, prestart, preend, poststart, postend):
            if prestart > preend:
                return None
            root = TreeNode(preorder[prestart])
            if prestart == preend:
                return root
            index = h[preorder[prestart + 1]]
            size = index - poststart + 1

            root.left = construct(preorder, postorder, prestart + 1, prestart + size, poststart, poststart + size - 1)
            root.right = construct(preorder, postorder, prestart + size + 1, preend, index + 1, postend - 1)
            return root


        return construct(preorder, postorder, 0, len(preorder) - 1, 0, len(postorder) - 1)
        