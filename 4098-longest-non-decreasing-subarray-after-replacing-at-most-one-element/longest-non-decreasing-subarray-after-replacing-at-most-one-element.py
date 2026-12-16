class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        res = 1
        dp1 = 1
        dp2 = 1
        prev_without = nums[0]
        prev_with = float('-inf')

        for i in range(1,len(nums)):
            if prev_with <= nums[i]:
                dp2 = dp2 + 1
                prev_with = nums[i]
            else:
                dp2 = dp1 + 1
                prev_with = nums[i - 1]
            if  prev_without <= nums[i]:
                dp1 = dp1 + 1
            else:
                dp1 = 1
            prev_without = nums[i]
            res = max(res, dp2)
            
        prev_without = nums[len(nums) - 1]
        prev_with = float('inf')
        dp1 = 1
        dp2 = 1
        for i in range(len(nums) - 2, -1, -1):
            if prev_with >= nums[i]:
                dp2 = dp2 + 1
                prev_with = nums[i]
            else:
                dp2 = dp1 + 1
                prev_with = nums[i + 1]
            if  prev_without >= nums[i]:
                dp1 = dp1 + 1
            else:
                dp1 = 1
            prev_without = nums[i]
            res = max(res, dp2)

        return res
        

        
        