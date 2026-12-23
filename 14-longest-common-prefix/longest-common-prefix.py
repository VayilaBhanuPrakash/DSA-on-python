class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        def isSame(i, strs):
            if i >= len(strs[0]):
                return False
            first = strs[0][i]
            for ele in strs:
                if i >= len(ele) or ele[i] != first:
                    return False
            return True

        n = len(strs)
        for i in range(len(strs[0])):
            if not isSame(i, strs):
                return strs[0][:i]
            
        return strs[0]

        