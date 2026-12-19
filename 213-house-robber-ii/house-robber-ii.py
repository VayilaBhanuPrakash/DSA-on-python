class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return max(nums)
        def robb(nums):
            if n <= 2:
                return max(nums)
            prev2 = nums[0]
            prev1 = max(nums[0], nums[1])
            for i in range(2, n - 1):
                curr = max(nums[i] + prev2, prev1)
                prev2 = prev1
                prev1 = curr
            return prev1
        
        return max(robb(nums[: n - 1]), robb(nums[1 : ]))
            