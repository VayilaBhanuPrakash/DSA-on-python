# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def buildParent(root, parent):
            if not root:
                return
            h[root] = parent
            buildParent(root.left, root)
            buildParent(root.right, root)

        h = {}
        buildParent(root, None)

        sett = set()
        while p:
            sett.add(p)
            p = h[p]
        
        while q:
            if q in sett:
                return q
            q = h[q]

        

        