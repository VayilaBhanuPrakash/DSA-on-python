class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        def solve(i, j):
            if i >= n1:
                summ = 0
                for j in range(j, n2):
                    summ = summ + ord(s2[j])
                return summ
            if j >= n2:
                summ = 0
                for i in range(i, n1):
                    summ = summ + ord(s1[i])
                return summ
            if dp[i][j] != -1:
                return dp[i][j]
            if s1[i] == s2[j]:
                dp[i][j] = solve(i + 1, j + 1)
                return dp[i][j]
            else:
                dp[i][j] = min(ord(s1[i]) + solve(i + 1, j), ord(s2[j]) + solve(i, j + 1))
                return dp[i][j]
        
        n1 = len(s1)
        n2 = len(s2)
        dp = [[-1] * n2 for _ in range(n1)]
        return solve(0, 0)

        