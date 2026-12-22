class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        def solve(i, j):
            if i >= n1 or j >= n2:
                return max(n2 - j, n1 - i)
            
            if dp[i][j] != -1:
                return dp[i][j]
                
            if word1[i] == word2[j]:
                dp[i][j] = solve(i + 1, j + 1) 
                return dp[i][j]
            else:
                dp[i][j] = 1 + min(
                    solve(i + 1, j),
                    solve(i + 1, j + 1),
                    solve(i, j + 1)
                )
                return dp[i][j]

        n1 = len(word1)
        n2 = len(word2)
        dp = [[-1] * n2 for _ in range(n1)]

        return solve(0, 0)
        