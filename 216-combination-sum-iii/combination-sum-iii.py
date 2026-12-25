class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        def backtrack(comb, summ):
            if len(comb) == k and summ == n and comb not in res:
                res.append(comb)
                return
            if summ >= n:
                return
            start = comb[-1] + 1 if comb else 1
            for i in range(start, 10):
                backtrack(comb + [i], summ + i)

        backtrack([], 0)
        return res
        