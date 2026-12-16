class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        def dfs(image, row, col, initial_color, color):
            if row < 0 or row >= rows or col < 0 or col >= cols or image[row][col] != initial_color:
                return
            image[row][col] = color

            dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
            for r, c in dirs:
                dfs(image, row + r, col + c, initial_color, color)
            

        rows = len(image)
        cols = len(image[0])
        initial_color = image[sr][sc]
        if initial_color == color:
            return image
        dfs(image, sr, sc, initial_color, color)
        return image

        