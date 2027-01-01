class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        h = {}
        for ele in nums:
            if ele % 2 == 0:
                h[ele] = h.get(ele, 0) + 1
        if len(h) == 0:
            return -1
        freq = max(h.values())
        res = float('inf')
        for key, value in h.items():
            if value == freq:
                res = min(res, key)
        return res
        