class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        def bfs(row, col):
            queue = deque([(row, col)])
            board[row][col] = "#"
            while queue:
                r, c = queue.popleft()
                
                dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                for r1, c1 in dirs:
                    roww = r + r1
                    coll = c + c1
                    if not (roww < 0 or roww >= rows or coll < 0 or coll >= cols or board[roww][coll] != "O"):
                        queue.append((roww, coll))
                        board[roww][coll] = "#"
            
            


        rows = len(board)
        cols = len(board[0])
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "O" and (i == 0 or j == 0 or i == rows - 1 or j == cols - 1):
                    bfs(i,j)
        
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == "#":
                    board[i][j] = "O"
                else:
                    board[i][j] = "X"

        