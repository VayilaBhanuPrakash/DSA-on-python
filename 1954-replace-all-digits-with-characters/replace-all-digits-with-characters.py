class Solution:
    def replaceDigits(self, s: str) -> str:
        l = list(s)

        for i in range(1, len(s), 2):
            l[i] = chr(ord(l[i - 1]) + int(l[i]))
        
        return "".join(l)
        