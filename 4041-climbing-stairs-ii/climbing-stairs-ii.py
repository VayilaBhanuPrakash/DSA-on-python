class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        if n == 1:
            return costs[0] + 1
        dp = [0] * (n + 1)
        dp[0] = 0
        dp[1] = costs[0] + 1
        dp[2] = costs[1] + min((2 - 0) ** 2, (2 - 1) ** 2 + dp[1])
        for i in range(3, n + 1):
            dp[i] = costs[i - 1] + min(
                (i - (i - 3)) ** 2 + dp[i - 3],
                (i - (i - 2)) ** 2 + dp[i - 2],
                (i - (i - 1)) ** 2 + dp[i - 1]
            )
        return dp[n]

        


        