class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n = len(graph)
        outDegrees = [0] * n
        paths = [[] for _ in range(n)]
        queue = deque()
        for i in range(n):
            outDegrees[i] = len(graph[i])
            if outDegrees[i] == 0:
                queue.append(i)
            for node in graph[i]:
                paths[node].append(i)
        res = [False] * n
        while queue:
            node = queue.popleft()
            res[node] = True
            for childs in paths[node]:
                outDegrees[childs] -= 1
                if outDegrees[childs] == 0:
                    queue.append(childs)
        return [i for i in range(n) if res[i]]
        
        