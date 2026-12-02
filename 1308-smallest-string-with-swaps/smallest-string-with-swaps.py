class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        if not pairs:
            return s

        def bfs(i):
            queue = deque([i])
            g = []
            visited[i] = True
            while queue:
                size = len(queue)
                for i in range(size):
                    node = queue.popleft()
                    g.append(node)
                    for ele in graph[node]:
                        if not visited[ele]:
                            visited[ele] = True
                            queue.append(ele)
            return g

        n = len(s)
        graph = [[] for _ in range(n)]
        for pair in pairs:
            graph[pair[0]].append(pair[1])
            graph[pair[1]].append(pair[0])
        groups = []
        visited = [False] * len(s)
        for i in range(n):
            if visited[i]:
                continue
            groups.append(bfs(i))
        
        res = list(s)
        for group in groups:

            chars = [s[i] for i in group]
            chars.sort()
            i = 0
            for index in sorted(group):
                res[index] = chars[i]
                i += 1
        
        return "".join(res)
        

        