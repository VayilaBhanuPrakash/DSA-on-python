class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:

        rows = len(mat)
        cols = len(mat[0])
        res = [[-1] * cols for _ in range(rows)]
        queue = deque([])
        for i in range(rows):
            for j in range(cols):
                if mat[i][j] == 0:
                    res[i][j] = 0
                    queue.append([i,j])
        while queue:
            size = len(queue)
            for _ in range(size):
                i, j = queue.popleft()
                dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for r, c in dirs:
                    row, col = i + r, j + c
                    if row >= 0 and row < rows and col >= 0 and col < cols and res[row][col] == -1:
                        res[row][col] = res[i][j] + 1
                        queue.append([row, col])
        return res


        