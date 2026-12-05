class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            stack.pop() if stack and abs(ord(stack[-1]) - ord(ch)) in (1, 25) else stack.append(ch)
        return "".join(stack)

        