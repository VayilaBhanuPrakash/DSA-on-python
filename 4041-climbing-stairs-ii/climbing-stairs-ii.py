class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        if n == 1:
            return costs[0] + 1
        first = 0
        second = costs[0] + 1
        third = costs[1] + min((2 - 0) ** 2, (2 - 1) ** 2 + second)
        curr = third
        for i in range(3, n + 1):
            curr = costs[i - 1] + min(
                (i - (i - 3)) ** 2 + first,
                (i - (i - 2)) ** 2 + second,
                (i - (i - 1)) ** 2 + third
            )
            first = second
            second = third
            third = curr
        return curr

        


        