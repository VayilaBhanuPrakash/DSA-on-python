class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        queue =  deque([1])
        visited = [False] * (n * n + 1)
        visited[1] = True
        count = 1
        while queue:
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                for i in range(node + 1, min(node + 6, n * n) + 1):
                    row = n - 1 - (i - 1) // n
                    if (row % 2 != 0 and n % 2 == 0) or (row % 2 == 0 and n % 2 != 0):
                        col = (i - 1) % n
                    else:
                        col = n - ((i - 1) % n) - 1

                    curr = board[row][col] if board[row][col] != -1 and i != n * n else i
                    if curr == n * n:
                        return count
                    if not visited[curr]:
                        queue.append(curr)
                        visited[curr] = True
            count += 1
        return -1

        