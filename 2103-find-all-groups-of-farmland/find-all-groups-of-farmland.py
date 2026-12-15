class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        def dfs(row, col):
            nonlocal r2
            nonlocal c2
            if row >= rows or col >= cols:
                return
            if land[row][col] == 1:
                land[row][col] = 0
                r2 = max(r2, row)
                c2 = max(c2, col)
                dfs(row + 1, col)
                dfs(row, col + 1)

        rows = len(land)
        cols = len(land[0])
        res = []
        r1 = 0
        flag = 0
        while r1 < rows:
            c1 = 0
            while c1 < cols:
                if land[r1][c1] == 1:
                    r2 = r1
                    c2 = c1
                    dfs(r1, c1)
                    res.append([r1, c1, r2, c2])
                    if r2 == rows - 1 and c2 == cols - 1:
                        flag = 1
                        break
                c1 += 1
            r1 += 1
            if flag:
                break
        return res

        