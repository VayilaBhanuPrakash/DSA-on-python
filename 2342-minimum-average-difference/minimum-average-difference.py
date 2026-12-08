class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix_sum = [0] * n
        prefix_sum[0] = nums[0]

        for i in range(1, n):
            prefix_sum[i] = prefix_sum[i - 1] + nums[i]
        
        min_avg = float('inf')
        min_index = -1
        for i in range(n):
            first_avg = prefix_sum[i] // (i + 1)
            if i == n - 1:
                last_avg = 0
            else:
                last_avg = (prefix_sum[n - 1] - prefix_sum[i]) // (n - i - 1)

            diff = abs(first_avg - last_avg)
            if diff < min_avg:
                min_avg = diff
                min_index = i
        
        return min_index