class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        visited = [False] * len(isConnected)
        res = 0
        for i in range(len(isConnected)):
            if not visited[i]:
                queue = deque([i])
                res += 1
                while queue:
                    node = queue.popleft()
                    visited[node] = True
                    for j in range(len(isConnected[node])):
                        if isConnected[node][j] == 1 and not visited[j]:
                            queue.append(j)
        
        return res
                    
        