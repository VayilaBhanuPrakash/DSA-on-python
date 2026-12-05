class Solution:
    def decryptMessage(self, s: str) -> str:
        alpha = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        l = s.split()
        res = []
        for message in l:
            word, num = message.split("#")
            num = int(num) % 26
            for letter in word:
                res.append(alpha[ord(letter) - 97 - num])
            res.append(" ")
        return "".join(res[:len(res) - 1])
        
            
                

        
        