class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = float('-inf')
        max2 = float('-inf')
        min1 = float('inf')
        min2 = float('inf')

        for ele in nums:
            if ele > max1:
                max2 = max1
                max1 = ele
            elif ele > max2:
                max2 = ele
            
            if ele < min1:
                min2 = min1
                min1 = ele
            elif ele < min2:
                min2 = ele
        product = max(abs(max1 * min1), abs(max1 * max2), abs(min1 * min2))
        return product * 100000  