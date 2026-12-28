class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:

        def solve(i, j, k):
            if i == n1 and j == n2 and k == n3:
                return True

            if dp[i][j][k] != -1:
                return dp[i][j][k]

            if i < n1 and j < n2 and k < n3 and s1[i] == s3[k] and s2[j] == s3[k]:
                dp[i][j][k] = solve(i + 1, j, k + 1) or solve(i, j + 1, k + 1)
                return dp[i][j][k]

            if i < n1 and k < n3 and s1[i] == s3[k]:
                dp[i][j][k] = solve(i + 1, j, k + 1)
                return dp[i][j][k]

            if j < n2 and k < n3 and s2[j] == s3[k]:
                dp[i][j][k] = solve(i, j + 1, k + 1)
                return dp[i][j][k]
            
            return False
        n1 = len(s1)
        n2 = len(s2)
        n3 = len(s3)
        dp = [[[-1] * (n3 + 1) for _ in range(n2 + 1)] for _ in range(n1 + 1)]
        return solve(0, 0, 0)
        