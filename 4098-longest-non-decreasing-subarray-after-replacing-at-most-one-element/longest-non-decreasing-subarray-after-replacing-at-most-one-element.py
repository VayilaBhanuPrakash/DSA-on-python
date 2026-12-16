class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        res = 1
        dp1 = 1
        dp2 = 1
        prev_with = float('-inf')

        for i in range(1, n):
            if prev_with <= nums[i]:
                dp2 += 1
                prev_with = nums[i]
            else:
                dp2 = dp1 + 1
                prev_with = nums[i - 1]
            if  nums[i - 1] <= nums[i]:
                dp1 += 1
            else:
                dp1 = 1
            res = max(res, dp2)

        dp1 = 1
        dp2 = 1
        prev_with = float('inf')
        
        for i in range(n - 2, -1, -1):
            if prev_with >= nums[i]:
                dp2 += 1
                prev_with = nums[i]
            else:
                dp2 = dp1 + 1
                prev_with = nums[i + 1]
            if nums[i + 1] >= nums[i]:
                dp1 += 1
            else:
                dp1 = 1
            res = max(res, dp2)
        return res



        