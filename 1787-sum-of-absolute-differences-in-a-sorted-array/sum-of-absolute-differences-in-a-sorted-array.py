class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_sum = [0] * n
        prefix_sum[0] = nums[0]

        for i in range(1, n):
            prefix_sum[i] = prefix_sum[i - 1] + nums[i]

        res = [0] * n
        res[0] = prefix_sum[n - 1] - (nums[0] * n)
        res[n - 1] = (nums[n - 1] * n) - prefix_sum[n - 1]

        for i in range(1, n - 1):
            left = (nums[i] * (i + 1)) - prefix_sum[i]
            right = (prefix_sum[n - 1] - prefix_sum[i]) - (nums[i] * (n - i - 1))
            res[i] = left + right
        
        return res
        