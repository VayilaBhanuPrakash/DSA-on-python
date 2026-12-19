class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        count =  0
        for i in range(len(words)):
            count += len(words[i])
            if count >= len(s):
                return s == "".join(words[: i + 1])
       
        return False
        