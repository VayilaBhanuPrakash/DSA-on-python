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

        res = 0
        i = 0
        count = 0
        while i < n:
            count += d[i]
            if count == 0:
                res += 1
                for j in range(i + 1, min(n, i + 3)):
                    count += d[j]
                i += 2
            i += 1
        
        return res
                