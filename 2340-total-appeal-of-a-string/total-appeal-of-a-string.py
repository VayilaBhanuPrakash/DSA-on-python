class Solution:
    def appealSum(self, s: str) -> int:
    
        n = len(s)
        h = [0] * 26
        h[ord(s[0]) - 97] = 1
        dp = 1
        res = 1
        for i in range(1, n):
            dp = dp + i + 1 - h[ord(s[i]) - 97]
            h[ord(s[i]) - 97] = i + 1
            res += dp
        
        return res

        
        