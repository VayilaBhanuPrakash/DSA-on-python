# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        
        res = 1
        queue = deque([root])

        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.popleft()
                if node.left == None and node.right == None:
                    return res
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)   
            res += 1
        return res
        