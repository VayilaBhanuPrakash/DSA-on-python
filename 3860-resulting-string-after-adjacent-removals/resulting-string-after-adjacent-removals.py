class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        i = 0
        j = len(s) - 1
        while i <= j:
            if not stack:
                stack.append(s[i])
                i += 1
            else:
                if abs(ord(stack[-1]) - ord(s[i])) == 1 or (stack[-1] == "a" and s[i] == "z") or (stack[-1] == "z" and s[i] == "a"):
                    stack.pop()
                    i += 1
                else:
                    stack.append(s[i])
                    i += 1
        
        return "".join(stack)
        