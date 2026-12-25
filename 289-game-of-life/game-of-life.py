class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        def findNei(i, j):
            dirs = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
            count = 0
            for r, c in dirs:
                row = i + r
                col = j + c
                if row >= 0 and row < rows and col >= 0 and col < cols and (board[row][col] == 1 or board[row][col] == 2):    
                    count += 1
            return count

        rows = len(board)
        cols = len(board[0])
        for i in range(rows):
            for j in range(cols):
                nei = findNei(i, j)
                if board[i][j] == 0:
                    if nei == 3:
                        board[i][j] = 3
                else:
                    if nei == 2 or nei == 3:
                        continue
                    else:
                        board[i][j] = 2

        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 2:
                    board[i][j] = 0
                elif board[i][j] == 3:
                    board[i][j] = 1
    
                    

                

        