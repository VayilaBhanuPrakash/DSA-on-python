class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        h = {}
        for i in range(len(nums)):
            h[nums[i]] = i
        
        for i, j in operations:
            index = h[i]
            nums[index] = j
            h[j] = index
        return nums
        