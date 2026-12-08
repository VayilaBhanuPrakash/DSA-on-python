class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)

        prefix_sum = 0
        total = sum(nums)

        min_avg = float('inf')
        min_index = -1

        for i in range(n - 1):
            prefix_sum += nums[i]
            first_avg = prefix_sum // (i + 1)
            last_avg = (total - prefix_sum) // (n - i - 1)
            
            diff = abs(first_avg - last_avg)
            if diff < min_avg:
                min_avg = diff
                min_index = i
        if (total // n) < min_avg:
            min_index = n - 1
        
        return min_index