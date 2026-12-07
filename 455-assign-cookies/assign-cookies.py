class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        child = 0
        res = 0
        for cookie in s:
            if child < len(g) and cookie >= g[child]:
                res += 1
                child += 1
        return res


        