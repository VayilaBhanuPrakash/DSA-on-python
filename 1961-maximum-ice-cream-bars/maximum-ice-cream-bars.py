class Solution:
    def maxIceCream(self, costs: list[int], coins: int) -> int:
        costs.sort()
        res = 0
        i = 0
        while i < len(costs) and coins >= costs[i]:
            coins -= costs[i]
            i += 1
        return i
        