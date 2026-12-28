class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        bulbs = [False] * n
        reach = -1
        for i in range(n):
            if lights[i]:
                reach = max(reach, i + lights[i])
            if i <= reach:
                bulbs[i] = True
        reach = n
    
        for i in range(n - 1, -1, -1):
            if lights[i]:
                reach = min(reach, i - lights[i])
            if i >= reach:
                bulbs[i] = True

        res = 0
        i = 0
        while i < n:
            if not bulbs[i]:
                i += 3
                res += 1
            else:
                i += 1
        
        return res




        