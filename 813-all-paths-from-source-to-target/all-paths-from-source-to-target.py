class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:

        res = []
        queue = deque([[0]])
        while queue:
            path = queue.popleft()
            if path[-1] == len(graph) - 1:
                res.append(path.copy())
        
            for ele in graph[path[-1]]:
                new_path = path.copy()
                new_path.append(ele)
                queue.append(new_path.copy())
        return res

                
        