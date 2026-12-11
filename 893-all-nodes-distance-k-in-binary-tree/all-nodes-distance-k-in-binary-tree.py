# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        h = {root : None}
        def buildParent(root, Parent):
            if not root:
                return
            h[root] = Parent
            buildParent(root.left, root)
            buildParent(root.right, root)

        buildParent(root.left, root)
        buildParent(root.right, root)

        queue = deque([target])
        visited = {target}
        distance = 0
        while queue:
            size = len(queue)
            print([node.val for node in queue])
            if distance == k:
                break
            for i in range(size):
                node = queue.popleft()
                if node.left and node.left not in visited:
                    visited.add(node.left)
                    queue.append(node.left)
                if node.right and node.right not in visited:
                    visited.add(node.right)
                    queue.append(node.right)
                if h[node] and h[node] not in visited:
                    visited.add(h[node])
                    queue.append(h[node])
            distance += 1
        return [node.val for node in queue]



            


        

        