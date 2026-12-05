class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def robb(num):
            if len(num) == 1:
                return num[0]
            dp = [0] * len(num)
            dp[0] = num[0]
            dp[1] = max(num[0],num[1])
            for i in range(2,len(num)):
                dp[i] = max(dp[i - 1], num[i] + dp[i - 2])
            
            return dp[-1]
        
        return max(robb(nums[1 : ]),robb(nums[0 : len(nums) - 1]))


        