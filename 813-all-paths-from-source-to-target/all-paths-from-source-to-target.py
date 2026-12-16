class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:


        def dfs(path):
            node = path[-1]
            if node == len(graph) - 1:
                res.append(path.copy())
                return
            
            for ele in graph[node]:
                path.append(ele)
                dfs(path.copy())
                path.remove(ele)
        res = []
        path = [0]
        dfs(path)
        return res

                
        