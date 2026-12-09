class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        n = len(s)
        res = [0] * (n + 1)
        
        minn = 0
        maxx = n

        for i in range(n):
            if s[i] == "I":
                res[i] = minn
                minn += 1
            else:
                res[i] = maxx
                maxx -= 1
        res[n] = minn

        return res
        