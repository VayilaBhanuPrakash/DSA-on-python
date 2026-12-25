class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        subsets = [[]]
        res = []
        for i in range(1, 10):
            size = len(subsets)
            for j in range(size):
                subsets.append(subsets[j] + [i])
        for subset in subsets:
            if len(subset) == k and sum(subset) == n:
                res.append(subset)
        return res
        