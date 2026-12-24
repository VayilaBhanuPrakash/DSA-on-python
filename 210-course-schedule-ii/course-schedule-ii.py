class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        def bfs(q):
            queue = deque(q)
            while queue:
                parent = queue.popleft()
                res.append(parent)
                for childs in h[parent]:
                    if indegrees[childs] > 0:
                        indegrees[childs] = indegrees[childs] - 1
                        if indegrees[childs] == 0:
                            queue.append(childs)
            
            return sum(indegrees) == 0

        indegrees = [0] * numCourses
        h = [[] for _ in range(numCourses)]
        res = []
        for i, j in prerequisites:
            h[j].append(i)
            indegrees[i] += 1
        start = [i for i in range(numCourses) if indegrees[i] == 0]
      
        return res if bfs(start) else []
        