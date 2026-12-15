class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        #HIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII



















































































































































































        rows = len(grid)
        cols = len(grid[0])
        dp = [[0] * cols for _ in range(rows)]
        res = 0
        for i in range(rows):
            for j in range(cols):
                if not grid[i][j]:
                    dp[i][j] = -1
                elif i == 0 or j == 0 or j == cols - 1:
                    dp[i][j] = 0
                else:
                    dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j], dp[i - 1][j + 1]) + 1
                    res += dp[i][j]
        
        for i in range(rows - 1, -1, -1):
            for j in range(cols):
                if not grid[i][j]:
                    dp[i][j] = -1
                elif i == rows - 1 or j == 0 or j == cols - 1:
                    dp[i][j] = 0
                else:
                    dp[i][j] = min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1]) + 1
                    res += dp[i][j]
        
        return res
                
