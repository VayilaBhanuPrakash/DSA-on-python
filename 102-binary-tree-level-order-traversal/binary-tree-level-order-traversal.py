# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []
        level = 0
        def inorder(root,level):
            if not root:
                return
            
            if len(res) == level:
                res.append([])

            res[level].append(root.val)
            inorder(root.left,level + 1)
            inorder(root.right, level + 1)
        inorder(root,level)
        return res
            


        
        