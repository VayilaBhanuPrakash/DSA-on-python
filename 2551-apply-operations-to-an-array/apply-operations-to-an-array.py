class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        res = [0] * len(nums)
        index = 0
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                nums[i] = nums[i] * 2
                nums[i + 1] = 0
            if nums[i] != 0:
                res[index] = nums[i]
                index += 1
        res[index] = nums[-1]
        return res

        