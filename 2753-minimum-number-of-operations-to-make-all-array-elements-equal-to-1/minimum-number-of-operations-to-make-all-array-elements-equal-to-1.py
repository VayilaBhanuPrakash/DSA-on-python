from math import gcd
class Solution:

    def minOperations(self, nums: List[int]) -> int:
        count = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
        
        if count > 0:
            return len(nums) - count
        
        min_subarray = len(nums) + 1
        for i in range(len(nums)):
            g = 0
            for j in range(i, len(nums)):
                g = gcd(g, nums[j])
                if g == 1:
                    min_subarray = min(min_subarray, j - i + 1)
                    break

        if min_subarray == len(nums) + 1:
            return -1

        res = len(nums) + (min_subarray - 1) - 1
        return res
        


        

        