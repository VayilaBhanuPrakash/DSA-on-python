class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        cost = [0] * (max(costs) + 1)
        for ele in costs:
            cost[ele] += 1
        res = 0
        for i in range(len(cost)):
            if cost[i] == 0:
                continue
            elif coins >= (cost[i] * i):
                res += cost[i]
                coins -= (cost[i] * i)
            else:
                for j in range(cost[i]):
                    if coins < i:
                        return res
                    coins -= i
                    res += 1
        return len(costs)


            
           


        