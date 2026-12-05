class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            if not stack:
                stack.append(s[i])
            else:
                if abs(ord(stack[-1]) - ord(s[i])) == 1 or (stack[-1] == "a" and s[i] == "z") or (stack[-1] == "z" and s[i] == "a"):
                    stack.pop()
                else:
                    stack.append(s[i])
        
        return "".join(stack)


        