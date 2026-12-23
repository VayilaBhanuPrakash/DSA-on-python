class Solution:
    def appealSum(self, s: str) -> int:
    
        n = len(s)
        dp = [-1] * n
        h = {s[0] : 1}
        dp[0] = 1

        for i in range(1, n):
            dp[i] = dp[i - 1] + (i + 1 - ((h.get(s[i], 0))))
            h[s[i]] = i + 1
        
        return sum(dp)

        
        