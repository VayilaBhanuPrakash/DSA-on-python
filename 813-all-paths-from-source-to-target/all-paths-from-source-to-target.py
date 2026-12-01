class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:

        def dfs(node, graph, path, res):
            if node == len(graph) - 1:
                res.append(path.copy())
                return
            
            for ele in graph[node]:
                path.append(ele)
                #print(path)
                dfs(ele, graph, path, res)
                path.remove(ele)
            
        path = [0]
        res = []
        dfs(0, graph, path, res)
        return res
