class Solution:
    def decryptMessage(self, s: str) -> str:
        alpha = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        l = s.split()
        res = []
        for message in l:
            i = len(message) - 1
            while message[i].isdigit():
                i -= 1
            num = int(message[i + 1 : ]) % 26
            i = 0
            while message[i].isalpha():
                res.append(alpha[ord(message[i]) - 97 - num])
                i += 1
            res.append(" ")
        
        return "".join(res[:len(res) - 1])
        
            
                

        
        