class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n
        for i in range(1, m):
            prev = 1
            for j in range(1, n):
               dp[j] = dp[j] + prev
               prev = dp[j]
        return dp[n - 1]
        
            

        