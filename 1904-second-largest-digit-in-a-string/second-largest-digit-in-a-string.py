class Solution:
    def secondHighest(self, s: str) -> int:
        first = float('-inf')
        second = float('-inf')
        for ele in s:
            if ele.isdigit():
                if first < int(ele):
                    second = first
                    first = int(ele)
                elif first != int(ele) and second < int(ele):
                    second = int(ele)
        return second if second >= 0 else -1
        