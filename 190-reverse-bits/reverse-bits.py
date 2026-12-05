class Solution:
    def reverseBits(self, n: int) -> int:
        binary = bin(n)
        res = 0
        binary = "0" * (32 - len(binary) + 2) + binary[2:]
    
        for i in range(len(binary)):
            res += (2 ** i) * int(binary[i])
        
        return res


        