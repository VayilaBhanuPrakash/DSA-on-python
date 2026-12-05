class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        queue = deque([])
        stack = list(senate)
        d = 0
        r = 0
        flag1 = 1
        flag2 = 1
        while flag1 and flag2:
            flag1 = 0
            flag2 = 0
            for ele in stack:
                if ele == "D":
                    flag1 = 1
                    if r > 0:
                        r -= 1
                    else:
                        d += 1
                        queue.append(ele)
                else:
                    flag2 = 1
                    if d > 0:
                        d -= 1
                    else:
                        r += 1
                        queue.append(ele)
            stack = list(queue)
            queue = deque([])
        return "Radiant" if stack[0] == "R" else "Dire"
        