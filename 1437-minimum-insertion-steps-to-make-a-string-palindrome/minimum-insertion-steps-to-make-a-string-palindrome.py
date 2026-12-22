class Solution:
    def minInsertions(self, s: str) -> int:

        def solve(i, j):
            if i >= j:
                return 0
            if dp[i][j] != -1:
                return dp[i][j]
            if s[i] == s[j]:
                dp[i][j] = solve(i + 1, j - 1)
                return dp[i][j]
            else:
                dp[i][j] = 1 + min(solve(i, j - 1), solve(i + 1, j))
                return dp[i][j]
        
        n = len(s)
        dp = [[-1] * n for _ in range(n)]
        return solve(0, len(s) -  1) 
        