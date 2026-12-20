class Solution:
    def canCross(self, stones: list[int]) -> bool:
        def solve(stone, step):
            if stone == n - 1:
                return True
            
            if dp[stone][step] != -1:
                return dp[stone][step]
            for jump in range(step - 1, step + 2):
                if jump <= 0:
                    continue
                next = stones[stone] + jump
                if next in h:
                    dp[h[next]][jump] = solve(h[next], jump)
                    if dp[h[next]][jump]:
                        return True
            dp[stone][step] = False
            return False
                

        n = len(stones)
        h = {}
        for i in range(n):
            h[stones[i]] = i

        if stones[1] > 1:
            return False
        dp = [[-1] * (n + 1) for _ in range(n)]
        return solve(1, 1)
        