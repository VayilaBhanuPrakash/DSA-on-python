class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        res = 1
        dp1 = [0] * len(nums)
        dp2 = [0] * len(nums)
        dp1[0] = 1
        dp2[0] = 1
        prev_without = nums[0]
        prev_with = float('-inf')

        for i in range(1, n):
            if prev_with <= nums[i]:
                dp2[i] = dp2[i - 1] + 1
                prev_with = nums[i]
            else:
                dp2[i] = dp1[i - 1] + 1
                prev_with = nums[i - 1]
            if  nums[i - 1] <= nums[i]:
                dp1[i] = dp1[i - 1] + 1
            else:
                dp1[i] = 1
        res = max(res, max(dp2))
        dp1[n - 1] = 1
        dp2[n - 1] = 1

        prev_with = float('inf')
        for i in range(n - 2, -1, -1):
            if prev_with >= nums[i]:
                dp2[i] = dp2[i + 1] + 1
                prev_with = nums[i]
            else:
                dp2[i] = dp1[i + 1] + 1
                prev_with = nums[i + 1]
            if nums[i + 1] >= nums[i]:
                dp1[i] = dp1[i + 1] + 1
            else:
                dp1[i] = 1
        return max(res, max(dp2))




        