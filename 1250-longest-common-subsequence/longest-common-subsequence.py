class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        def solve(i, j):
            if i >= n1 or j >= n2:
                return 0
            if dp[i][j] != -1:
                return dp[i][j]
            
            if text1[i] == text2[j]:
                dp[i][j] = 1 + solve(i + 1, j + 1)
                return dp[i][j]
            else:
                dp[i][j] = max(solve(i, j + 1), solve(i + 1, j))
                return dp[i][j]
        n1 = len(text1)
        n2 = len(text2)
        dp = [[-1] * n2 for _ in range(n1)]   
        return solve(0, 0)
        