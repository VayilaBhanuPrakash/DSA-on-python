class Solution:
    def secondHighest(self, s: str) -> int:
        first = float('-inf')
        second = float('-inf')
        for ele in s:
            if ele.isdigit():
                digit = int(ele)
                if first < digit:
                    second = first
                    first = digit
                elif first != digit and second < digit:
                    second = digit
        return second if second >= 0 else -1
        