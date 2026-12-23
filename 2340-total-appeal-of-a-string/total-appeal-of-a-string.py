class Solution:
    def appealSum(self, s: str) -> int:
    
        n = len(s)
        h = [0] * 26
        h[ord(s[0]) - 97] = 1
        dp = [1] * n
        for i in range(1, n):
            dp[i] = dp[i - 1] + i + 1 - h[ord(s[i]) - 97]
            h[ord(s[i]) - 97] = i + 1
        return sum(dp)

        
        