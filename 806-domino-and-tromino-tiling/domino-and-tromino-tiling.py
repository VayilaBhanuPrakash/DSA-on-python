class Solution:
    def numTilings(self, n: int) -> int:
        if n == 1:
            return 1
        prev3 = 1
        prev2 = 1
        prev1 = 2
        for i in range(3, n + 1):
            temp = prev1 * 2 + prev3
            prev3 = prev2
            prev2 = prev1
            prev1 = temp 
        return prev1 % (10 ** 9 + 7)
        