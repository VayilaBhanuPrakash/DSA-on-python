# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class BstIterator:
    def __init__(self, root, reverse):
        self.stack = []
        self.reverse = reverse
        self.pushAll(root)
    
    def pushAll(self, root):
        while root:
            self.stack.append(root)
            if self.reverse:
                root = root.right
            else:
                root = root.left
    
    def next(self):
        node = self.stack.pop()
        if self.reverse:
            self.pushAll(node.left)
        else:
            self.pushAll(node.right)

        return node.val

class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        small = BstIterator(root, False)
        large = BstIterator(root, True)

        left = small.next()
        right = large.next()

        while left < right:
            if left + right == k:
                return True
            elif left + right < k:
                left = small.next()
            else:
                right = large.next()
        return False


        