class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        n = len(strs)
        if n == 1:
            return strs[0]
        for i in range(len(strs[0])):
            if i >= len(strs[0]):
                return strs[0][:i]
            first = strs[0][i]
            for ele in strs:
                if i >= len(ele) or ele[i] != first:
                    return strs[0][:i]
        return strs[0]

        