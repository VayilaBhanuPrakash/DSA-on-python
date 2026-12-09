class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mapping = {}
        for key, val in mappings:
            if key not in mapping:
                mapping[key] = [val]
            else:
                mapping[key].append(val)
        for i in range(len(s)):
            index = 0
            for j in range(i, len(s)):
                if s[j] == sub[index] or s[j] in mapping.get(sub[index], []):
                    index += 1
                else:
                    break
                if index == len(sub):
                    return True
        return False