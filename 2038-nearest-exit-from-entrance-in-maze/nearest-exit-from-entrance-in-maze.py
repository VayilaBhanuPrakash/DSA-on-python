class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        rows = len(maze)
        cols = len(maze[0])
        count = 1
        queue = deque([entrance])
        maze[entrance[0]][entrance[1]] = "+"     
        while queue:
            size = len(queue)
            for _ in range(size):
                i, j = queue.popleft()
                dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for r, c in dirs:
                    row = i + r
                    col = j + c
                    if row >= 0 and row < rows and col >= 0 and col < cols and maze[row][col] == ".":
                            maze[row][col] = "+"
                            queue.append([row, col])
                            if row == 0 or row == rows - 1 or col == 0 or col == cols - 1:
                                return count
            count += 1
        return -1
        
        