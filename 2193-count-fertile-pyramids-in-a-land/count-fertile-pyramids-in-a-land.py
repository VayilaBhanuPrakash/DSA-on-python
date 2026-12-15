class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])

        res = 0
        for i in range(rows):
            temp = [0] *  cols
            for j in range(cols):
                if not grid[i][j]:
                    temp[j] = -1
                elif i == 0 or j == 0 or j == cols - 1:
                    temp[j] = 0
                else:
                    temp[j] = min(dp[j - 1], dp[j], dp[j + 1]) + 1
                    res += temp[j]
            dp = temp
        
        for i in range(rows - 1, -1, -1):
            temp = [0] * cols
            for j in range(cols):
                if not grid[i][j]:
                    temp[j] = -1
                elif i == rows - 1 or j == 0 or j == cols - 1:
                    temp[j] = 0
                else:
                    temp[j] = min(dp[j - 1], dp[j], dp[j + 1]) + 1
                    res += temp[j]
            dp = temp
        return res
                
