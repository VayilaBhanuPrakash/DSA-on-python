class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:

        def dfs(image, original_color, color, row, col):
            if row < 0 or row >= len(image) or col < 0 or col >= len(image[0]) or original_color != image[row][col]:
                return
            
            image[row][col] = color

            dfs(image, original_color, color, row - 1, col)
            dfs(image, original_color, color, row, col - 1)
            dfs(image, original_color, color, row + 1, col)
            dfs(image, original_color, color, row, col + 1)


        original_color = image[sr][sc]
        if original_color == color:
            return image
        
        dfs(image, original_color, color, sr, sc)

        return image