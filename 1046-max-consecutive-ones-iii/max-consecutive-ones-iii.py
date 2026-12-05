class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        count = 0
        n = len(nums)
        maxx = 0
        for right in range(n):
            if nums[right] == 0:
                count += 1
            if count <= k:
                maxx = max(maxx, right - left + 1)
            while count > k:
                if nums[left] == 0:
                    count -= 1
                left += 1
        return maxx

            

