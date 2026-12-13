class Solution:
    def replaceDigits(self, s: str) -> str:
        l = list(s)
        for i in range(1, len(s), 2):
            l[i] = chr(ord(l[i - 1]) + ord(l[i]) - 48)
        
        return "".join(l)
        