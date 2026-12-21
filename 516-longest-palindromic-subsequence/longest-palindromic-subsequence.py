class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        def solve(i, j):
            if i >= n or j >= n:
                return 0
            if dp[i][j] != -1:
                return dp[i][j]
            if s[i] == rev[j]:
                dp[i][j] = 1 + solve(i + 1, j + 1)
                return dp[i][j]
            else:
                dp[i][j] = max(solve(i + 1, j), solve(i, j + 1))
                return dp[i][j]
            


        n = len(s)
        rev = "".join(list(s)[::-1])
        dp = [[-1] * (n + 1) for _ in range(n + 1)]
        return solve(0, 0)
        