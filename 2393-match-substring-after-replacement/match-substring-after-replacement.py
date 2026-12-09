class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        h = {}
        for key, val in mappings:
            if key not in h:
                h[key] = {val}
            else:
                h[key].add(val)
        for i in range(len(s)):
            index = 0
            for j in range(i, len(s)):
                if s[j] == sub[index] or s[j] in h.get(sub[index], set()):
                    index += 1
                else:
                    break
                if index == len(sub):
                    return True
        return False
        