# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        res = []
        queue = deque([root])
        flag = True
        while queue:
            size = len(queue)
            temp = deque()
            for i in range(size):
                node = queue.popleft()
                if flag:
                    temp.append(node.val)
                else:
                    temp.appendleft(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
            res.append(list(temp))
            flag = not flag
        
        return res


        