class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        cost.append(0)
        prev2 = cost[0]
        prev1 = cost[1]
        for i in range(2, len(cost)):
            temp = cost[i] + min(prev1, prev2)
            prev2 = prev1
            prev1 = temp
        return prev1
        