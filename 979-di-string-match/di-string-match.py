class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        res = [0] * (len(s) + 1)
        
        minn = 0
        maxx = len(s)

        for i in range(len(s)):
            if s[i] == "I":
                res[i] = minn
                minn += 1
            else:
                res[i] = maxx
                maxx -= 1
        res[len(s)] = minn

        return res
        