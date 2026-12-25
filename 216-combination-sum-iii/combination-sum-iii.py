class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        def backtrack(comb, summ):
            if len(comb) == k and summ == n and sorted(comb) not in res:
                res.append(sorted(comb))
                return
            if summ >= n:
                return
            for i in range(1, 10):
                if i not in comb:
                    backtrack(comb + [i], summ + i)

        backtrack([], 0)
        return res
        