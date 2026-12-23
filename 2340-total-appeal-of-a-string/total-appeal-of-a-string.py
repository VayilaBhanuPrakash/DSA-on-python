class Solution:
    def appealSum(self, s: str) -> int:
    
        n = len(s)
        h = {s[0] : 1}
        dp = 1
        res = 1
        for i in range(1, n):
            dp = dp + i + 1 - h.get(s[i], 0)
            h[s[i]] = i + 1
            res += dp
        
        return res

        
        