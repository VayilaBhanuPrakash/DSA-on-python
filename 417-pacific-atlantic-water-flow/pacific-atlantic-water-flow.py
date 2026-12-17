class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:

        def bfs(i, j, area):
            queue = deque([[i, j]])
            area[i][j] = True
            while queue:
                row, col = queue.popleft()
                dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                for r, c in dirs:
                    roww = row + r
                    coll = col + c
                    if roww >= 0 and roww < rows and coll >= 0 and coll < cols and heights[roww][coll] >= heights[row][col] and not area[roww][coll]:
                        queue.append([roww, coll])
                        area[roww][coll] = True


        rows = len(heights)
        cols = len(heights[0])
        pacific = [[False] * cols for _ in range(rows)]
        atlantic = [[False] * cols for _ in range(rows)]

        for i in range(rows):
            bfs(i, 0, pacific)
            bfs(i, cols - 1, atlantic)
        
        for j in range(cols):
            bfs(0, j, pacific)
            bfs(rows - 1, j, atlantic)

        res = []
        for i in range(rows):
            for j in range(cols):
                if pacific[i][j] and atlantic[i][j]:
                    res.append([i, j])
        
        return res
