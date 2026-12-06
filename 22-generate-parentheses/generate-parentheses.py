class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        def dfs(par,count):
            nonlocal res
            if count < 0 or count > n:
                return
            if len(par) == n * 2:
                if count == 0:
                    res.append(par)
                return


            dfs(par + "(", count + 1)
            dfs(par + ")", count - 1)
        
        res = []
        dfs("", 0)
        return res
        
        