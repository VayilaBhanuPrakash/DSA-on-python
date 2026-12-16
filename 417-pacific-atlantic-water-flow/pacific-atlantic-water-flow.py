class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        def dfs(r, c, area):  
            area[r][c] = True
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for rr, cc in dirs:
                row = r + rr
                col = c + cc
                if row < 0 or row >= rows or col < 0 or col >= cols or heights[row][col] < heights[r][c] or area[row][col] :
                    continue
                
                dfs(row, col, area)


        rows = len(heights)
        cols = len(heights[0])
        pacific = [[False] * cols for _ in range(rows)]
        atlantic = [[False] * cols for _ in range(rows)] 
        for i in range(rows):
            dfs(i, 0, pacific)
            dfs(i, cols - 1, atlantic)

        for j in range(cols):
            dfs(0, j, pacific)
            dfs(rows - 1, j, atlantic)
        
        res = []
        for i in range(rows):
            for j in range(cols):
                if pacific[i][j] and atlantic[i][j]:
                    res.append([i,j])

        return res
        