class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        h = {}
        for i in range(len(strs)):
            s = tuple(sorted(strs[i]))
            if s in h:
                h[s].append(strs[i])
            else:
                h[s] = [strs[i]]
        #print(h)
        res = []
        for anagrams in h.values():
            res.append(anagrams)     
        
        return res        