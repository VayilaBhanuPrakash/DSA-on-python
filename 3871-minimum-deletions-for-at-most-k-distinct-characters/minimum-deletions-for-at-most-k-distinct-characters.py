class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        h = [0] * 26
        for ele in s:
            h[ord(ele) - 97] += 1
        h.sort(reverse = True)
        res =  0
        for i in range(k, len(h)):
            res += h[i]
        return res
    
        
        

        