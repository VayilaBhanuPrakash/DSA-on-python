# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def buildParent(root,parent,h):
            if not root:
                return
            
            h[root] = parent
            buildParent(root.left,root,h)
            buildParent(root.right,root,h)
        h = {}
        buildParent(root,None,h)
        sett = set()
        while p:
            sett.add(p)
            p = h[p]
        while q:
            if q in sett:
                return q
            q = h[q]


        