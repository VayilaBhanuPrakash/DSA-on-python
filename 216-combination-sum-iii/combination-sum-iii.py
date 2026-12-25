class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        def backtrack(comb, summ):
            if summ > n:
                return
            if len(comb) == k and summ == n and sorted(comb) not in res:
                res.append(sorted(comb))
                return
            start = comb[-1] + 1 if comb else 1
            for i in range(start, 10):
                if i not in comb:
                    backtrack(comb + [i], summ + i)

        backtrack([], 0)
        return res
        