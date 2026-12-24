class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n = len(prices)
        if n == 1:
            return 0
        def solve(i, flag):
            if i == len(prices):
                return 0
            if not flag:
                if dp1[i] != -1:
                    return dp1[i]
                buy = solve(i + 1, True) - prices[i]
                nothing = solve(i + 1, False)
                dp1[i] = max(buy, nothing)
                return dp1[i]
            else:
                if dp2[i] != -1:
                    return dp2[i]
                sell = prices[i] + solve(i + 1, False) - fee
                nothing = solve(i + 1, True)
                dp2[i] = max(sell, nothing)
                return dp2[i]
        dp1 = [-1] * n
        dp2 = [-1] * n
        return solve(0, False)
        
        