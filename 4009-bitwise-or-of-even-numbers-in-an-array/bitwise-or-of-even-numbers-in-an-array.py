class Solution:
    def evenNumberBitwiseORs(self, nums: List[int]) -> int:
        res = 0
        for ele in nums:
            if ele % 2 == 0:
                res = res | ele
       
        return res
        