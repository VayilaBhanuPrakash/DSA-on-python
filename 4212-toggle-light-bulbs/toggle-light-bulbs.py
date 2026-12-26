class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = [False] * 101
        for ele in bulbs:
            res[ele] = not res[ele]
            
        return [i for i in range(1, 101) if res[i]]
        