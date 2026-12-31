class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        def solve(i, j):
            if i >= n1 and j < n2:
                return 0
            if j == n2:
                return 1
            if dp[i][j] != -1:
                return dp[i][j]

            if s[i] != t[j]:
                dp[i][j] = solve(i + 1, j)
                return dp[i][j]
            else:
                dp[i][j] = (solve(i + 1, j) + solve(i + 1, j + 1))
                return dp[i][j]
        n1 = len(s)
        n2 = len(t)
        dp = [[-1] * n2 for _ in range(n1)]
        return solve(0, 0)
        