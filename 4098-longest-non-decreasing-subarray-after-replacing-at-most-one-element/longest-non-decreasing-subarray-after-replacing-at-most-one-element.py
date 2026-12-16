class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        dp1 = [0] * len(nums)
        dp2 = [0] * len(nums)
        dp1[0] = 1
        dp2[0] = 1
        prev_without = nums[0]
        prev_with = float('-inf')

        for i in range(1,len(nums)):
            if  prev_without <= nums[i]:
                dp1[i] = dp1[i - 1] + 1
            else:
                dp1[i] = 1
            prev_without = nums[i]
            if prev_with <= nums[i]:
                dp2[i] = dp2[i - 1] + 1
                prev_with = nums[i]
            else:
                dp2[i] = dp1[i - 1] + 1
                prev_with = nums[i - 1]
        dp3 = [0] * len(nums)
        dp4 = [0] * len(nums)
        dp3[len(nums) - 1] = 1
        dp4[len(nums) - 1] = 1
        prev_without = nums[len(nums) - 1]
        prev_with = float('inf')

        for i in range(len(nums) - 2, -1, -1):
            if  prev_without >= nums[i]:
                dp3[i] = dp3[i + 1] + 1
            else:
                dp3[i] = 1
            prev_without = nums[i]
            if prev_with >= nums[i]:
                dp4[i] = dp4[i + 1] + 1
                prev_with = nums[i]
            else:
                dp4[i] = dp3[i + 1] + 1
                prev_with = nums[i + 1]
        return max(max(dp2), max(dp4))
        

        
        