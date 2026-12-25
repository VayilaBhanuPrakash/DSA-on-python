class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res = []
        def backtrack(comb, summ):
            if len(comb) == k and summ == n and sorted(list(comb)) not in res:
                res.append(sorted(list(comb)))
                return
            if summ >= n:
                return
            for i in range(1, 10):
                if i not in comb:
                    comb.add(i)
                    backtrack(comb, summ + i)
                    comb.remove(i)

        backtrack(set(), 0)
        return res
        