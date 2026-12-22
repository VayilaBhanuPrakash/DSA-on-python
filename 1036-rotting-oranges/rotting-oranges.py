class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        fresh = 0
        rotten = deque()
        rows = len(grid)
        cols = len(grid[0])
        for i in range(rows):
            for j in range(cols):
                if grid[i][j]  == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    rotten.append([i, j])
        res = 0
        while fresh and rotten:
            size = len(rotten)
            for i in range(size):
                i, j = rotten.popleft()
                dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for r, c in dirs:
                    row = i + r
                    col = j + c
                    if row  >= 0 and row < rows and col >= 0 and col < cols and grid[row][col] == 1:
                        grid[row][col] = 2
                        fresh -= 1
                        rotten.append([row, col])
            res += 1
        
        return res if not fresh else -1

        