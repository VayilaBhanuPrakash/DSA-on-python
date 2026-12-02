class Solution:
    def letterCombinations(self, digits: str) -> List[str]:

        def backtrack(index, curr):

            if index == n:
                res.append(curr)
                return

            letters = mapp[digits[index]]
            for chars in letters:
                backtrack(index + 1, curr + chars)

        mapp = {"2" : "abc", "3" : "def", "4" : "ghi", "5" : "jkl", "6" : "mno", "7" : "pqrs", "8" : "tuv", "9" : "wxyz"}
        
        res = []
        n = len(digits)
        backtrack(0, "")

        return res


        
                
        