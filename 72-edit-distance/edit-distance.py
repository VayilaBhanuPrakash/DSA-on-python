class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        def solve(word1, word2):
            n1 = len(word1)
            n2 = len(word2)
            prev = [-1] * (n1 + 1)
            for i in range(n1 + 1):
                prev[i] = i
        
            for i in range(1, n2 + 1):
                curr = [-1] * (n1 + 1)
                curr[0] = i
                for j in range(1, n1 + 1):
                    if word1[j - 1] == word2[i - 1]:
                        curr[j] = prev[j - 1]
                    else:
                        curr[j] = 1 + min(curr[j - 1], prev[j - 1], prev[j])
                prev = curr
            
            return prev[-1]

        if len(word1) < len(word2):
            return solve(word1, word2)
        else:
            return solve(word2, word1)
        




       
        