class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        def isSame(i, strs):
            first = strs[0][i]
            for ele in strs:
                if i >= len(ele) or ele[i] != first:
                    return False
            return True
            
        n = len(strs)
        if n == 1:
            return strs[0]
        for i in range(len(strs[0])):
            if i >= len(strs[0]):
                return strs[0][:i]
            if not isSame(i, strs):
                return strs[0][:i]
            
        return strs[0]

        