class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        n = len(nums)
        left = 0
        right = n - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] >= 0:
                right = mid - 1
            else:
                left = mid + 1
        neg_count = right + 1

        left = right + 1
        right = n - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] > 0:
                right = mid -  1
            else:
                left = mid + 1
        pos_count = n - left
        
        return max(neg_count, pos_count)
    
        