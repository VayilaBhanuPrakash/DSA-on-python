class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        def bfs(q):
            queue = deque(q)

            while queue:
                size = len(queue)
                for _ in range(size):
                    parent = queue.popleft()
                    for childs in h[parent]:
                        if indegrees[childs] > 0:
                            indegrees[childs] = indegrees[childs] - 1
                            if indegrees[childs] == 0:
                                queue.append(childs)
            
            return sum(indegrees) == 0

        indegrees = [0] * numCourses
        h = [[] for _ in range(numCourses)]
        for i, j in prerequisites:
            h[j].append(i)
            indegrees[i] += 1
        start = [i for i in range(numCourses) if indegrees[i] == 0]
        return bfs(start)
        
        