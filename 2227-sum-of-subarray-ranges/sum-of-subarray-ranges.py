class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res = 0
        for i in range(len(nums)):
            minn = nums[i]
            maxx = nums[i]
            for j in range(i + 1, len(nums)):
                minn = min(minn, nums[j])
                maxx = max(maxx, nums[j])
                res += (maxx- minn)
        
        return res
        