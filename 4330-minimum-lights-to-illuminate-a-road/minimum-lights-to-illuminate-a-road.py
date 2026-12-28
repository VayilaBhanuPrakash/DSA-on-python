class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)
        for i in range(n):
            if lights[i]:
                left = max(0,i - lights[i])
                right = min(n - 1,i + lights[i])
        
                d[left] += 1
                d[right + 1] -= 1

        bulbs = [1] * n
        count = 0
        for i in range(n):
            count += d[i]
            if count == 0:
                bulbs[i] = 0
        
        res = 0
        i = 0
        while i < n:
            if bulbs[i] == 0:
                res += 1
                i += 3
            else:
                i += 1
        return res
        