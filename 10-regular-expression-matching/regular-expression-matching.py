class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        def solve(i, j):
            print(i,j)
            if j == -1:
                return i == -1

            if dp[i][j] != -1:
                return dp[i][j]
            if i >= 0 and j >= 0 and (s[i] == p[j] or p[j] == "."):
                dp[i][j] = solve(i - 1, j - 1)
                return dp[i][j]
            elif p[j] == "*":
                notTake = solve(i, j - 2)
                take = False
                if i >= 0 and (p[j - 1] == s[i] or p[j - 1] == "."):
                    take = solve(i - 1, j)
                
                dp[i][j] = notTake or take
                return dp[i][j]
            else:
                return False            
        n1 = len(s)
        n2 = len(p)
        dp = [[-1] * (n2 + 1) for _ in range(n1 + 1)]
        return solve(n1 - 1, n2 - 1)
        