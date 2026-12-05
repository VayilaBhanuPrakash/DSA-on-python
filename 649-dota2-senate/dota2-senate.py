class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r_queue = deque([])
        d_queue = deque([])
        n = len(senate)
        for i in range(len(senate)):
            if senate[i] == "D":
                d_queue.append(i)
            else:
                r_queue.append(i)
        
        while r_queue and d_queue:
            r = r_queue.popleft()
            d = d_queue.popleft()

            if r < d:
                r_queue.append(r + n)
            else:
                d_queue.append(d + n)
        
        return "Radiant" if r_queue else "Dire"
        