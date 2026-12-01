class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:

        def dfs(node,isConnected,visited):
            visited[node] = True
            for i in range(len(isConnected)):
                if isConnected[node][i] == 1 and not visited[i]:
                    dfs(i,isConnected,visited)

        res = 0
        visited = [False] * len(isConnected)
        for i in range(len(isConnected)):
            #print(visited)
            if not visited[i]:
                res += 1
                dfs(i,isConnected,visited)

        return res    