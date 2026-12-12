# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        h = {}
        def buildParent(root, parent):
            if not root:
                return
            h[root] = parent
            buildParent(root.left, root)
            buildParent(root.right, root)
        
        buildParent(root, None)

        p_set = set()
        while p:
            p_set.add(p)
            p = h[p]
        while q:
            if q in p_set:
                return q
            q = h[q]



        

        

        