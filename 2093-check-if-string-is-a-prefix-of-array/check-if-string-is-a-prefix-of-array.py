class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        for j in range(len(words)):
            for k in range(len(words[j])):
                if i == len(s):
                    if k == 0:
                        return True
                    else:
                        return False

                if words[j][k] != s[i]:
                    return False
                i += 1
            
        return True if i >= len(s) else False
            
        