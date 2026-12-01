class Solution:
    def countVowelStrings(self, n: int) -> int:
        dp = [1] * 5
        for i in range(n):
            for j in range(1,5):
                dp[j] = dp[j - 1] + dp[j]
        return dp[-1]

        
        