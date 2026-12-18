class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        if n == 1:
            return costs[0] + 1
        first = 0
        second = costs[0] + 1
        third = costs[1] + min(4, 1 + second)
        curr = third
        for i in range(3, n + 1):
            curr = costs[i - 1] + min(
                9 + first,
                4 + second,
                1 + third
            )
            first = second
            second = third
            third = curr
        return curr

        


        