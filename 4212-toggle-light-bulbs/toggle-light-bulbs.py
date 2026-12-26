class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = [False] * 100
        for ele in bulbs:
            res[ele - 1] = not res[ele - 1]
            
        return [i for i in range(1, 101) if res[i - 1]]
        