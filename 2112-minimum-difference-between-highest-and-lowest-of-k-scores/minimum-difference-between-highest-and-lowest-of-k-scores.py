class Solution:
    def minimumDifference(self, nums: list[int], k: int) -> int:
        if k == 1:
            return 0
        nums.sort()
        minDiff = float(inf)
        for i in range(k - 1, len(nums)):
            minDiff = min(minDiff, nums[i] - nums[i - k + 1])
        return minDiff




        