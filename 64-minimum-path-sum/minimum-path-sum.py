class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dp = [0] * cols
        dp[0] = grid[0][0]
        for j in range(1, cols):
            dp[j] = dp[j - 1] + grid[0][j]
        
        for i in range(1, rows):
            for j in range(cols):
                if j == 0:
                    dp[j] += grid[i][j]
                else:
                    dp[j] = grid[i][j] + min(dp[j - 1], dp[j])
                
        return dp[-1]
        