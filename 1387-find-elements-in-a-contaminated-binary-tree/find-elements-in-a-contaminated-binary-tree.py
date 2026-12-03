# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class FindElements:

    def __init__(self, root: TreeNode | None):
        self.values = {0}
        root.val = 0
        queue = deque([root])
        while queue:
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                parent = node.val

                if node.left:
                    queue.append(node.left)
                    node.left.val = 2 * parent + 1
                    self.values.add(node.left.val)
                if node.right:
                    queue.append(node.right)
                    node.right.val = 2 * parent + 2
                    self.values.add(node.right.val)
                    
    def find(self, target: int) -> bool:
        return target in self.values
        


# Your FindElements object will be instantiated and called as such:
# obj = FindElements(root)
# param_1 = obj.find(target)