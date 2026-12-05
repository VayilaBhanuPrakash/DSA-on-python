class Solution:
    def decryptMessage(self, s: str) -> str:
        alpha = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        s = s + " "
        res = ""
        queue = deque([])
        for i in range(len(s)):
            if s[i] == " ":
                num = ""
                while queue[-1].isdigit():
                    num = queue.pop() + num
                num = int(num) % 26
                queue.pop()
                temp = []
                while queue:
                    temp.append(alpha[ord(queue.popleft()) - 97 - num])
                res = res + "".join(temp) + " "
            else:
                queue.append(s[i])
        return res[:len(res) - 1]
        