class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        res = set()
        queue = deque([[True] * n])
        button4 = {1}
        for i in range(4, n, 7):
            button4.add(i)
        while presses:
            size = len(queue)
            for _ in range(size):
                state = queue.popleft()
                for i in range(1, 5):
                    copy = state.copy()
                    if i == 1:
                        for j in range(n):
                            copy[j] = not copy[j]
                    elif i == 2:
                        for j in range(n):
                            if j % 2 == 1:
                                copy[j] = not copy[j]
                    elif i == 3:
                        for j in range(n):
                            if j % 2 == 0:
                                copy[j] = not copy[j]
                    else:
                        for j in range(n):
                            if j + 1 in button4:
                                copy[j] = not copy[j]
                    if presses == 1 and tuple(copy) not in res:
                        res.add(tuple(copy))
                    if copy not in queue:
                        queue.append(copy)
            presses -= 1
        return len(res)
        
                             



            


        