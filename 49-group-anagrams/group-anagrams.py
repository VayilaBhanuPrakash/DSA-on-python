class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        h = {}
        for i in range(len(strs)):
            s = tuple(sorted(strs[i]))
            if s in h:
                h[s].append(i)
            else:
                h[s] = [i]
        #print(h)
        res = []
        for indexes in h.values():
            temp = []
            for index in indexes:
                temp.append(strs[index])
            res.append(temp)
        
        return res        