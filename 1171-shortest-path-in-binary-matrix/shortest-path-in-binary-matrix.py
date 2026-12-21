class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1:
            return -1
        rows = len(grid)
        cols = len(grid[0])
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    grid[i][j] = -1
    
        grid[0][0] = 1

        queue = deque([[0,0]])

        while queue:
            size = len(queue)
            for i in range(size):
                i, j = queue.popleft()
                dirs = [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1), (0, 1), (0, -1)]
                for r, c in dirs:
                    row = i + r
                    col = j + c
                    if row >= 0 and row < rows and col >= 0 and col < cols and grid[row][col] == 0:
                        grid[row][col] = grid[i][j] + 1
                        queue.append([row,col])

        return grid[-1][-1] if grid[-1][-1] else -1
        