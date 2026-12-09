class Solution:
    def minIncrementForUnique(self, nums: list[int]) -> int:
        nums.sort()

        count = 0
        prev = nums[0]
        for i in range(1, len(nums)):
            if prev < nums[i]:
                prev = nums[i]
            else:
                req = prev - nums[i] + 1
                count += req
                prev = prev + 1
        return count

        