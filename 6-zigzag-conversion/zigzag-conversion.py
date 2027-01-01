class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n=len(s)
        if numRows>=n or numRows==1:
            return s
        res = [[] for _ in range(numRows)]
        index = 0
        inc = True
        for ele in s:
            res[index].append(ele)
            if index == 0:
                inc = True
                index += 1
            elif index < numRows - 1 and index >= 0:
                if inc:
                    index += 1
                else:
                    index -= 1
            elif index == numRows - 1:
                index -= 1
                inc = False
        ans = []
        for rows in res:
            ans += rows
        return "".join(ans)
        