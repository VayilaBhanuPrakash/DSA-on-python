class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp =  [[-1] * n for _ in range(m)]
        def solve(i, j):
            if i >= m or j >= n:
                return 0
            if i == m - 1 and j == n - 1:
                dp[i][j] = 1
                return 1 
            if dp[i][j] != -1:
                return dp[i][j]
            
            right = solve(i, j + 1)
            down = solve(i + 1, j)

            dp[i][j] = right + down
            return dp[i][j]
        
        solve(0,0)
        return dp[0][0]
            

        