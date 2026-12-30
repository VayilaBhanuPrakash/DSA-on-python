class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h = {}
        for ele in arr:
            h[ele] = h.get(ele, 0) + 1
        
        for ele in arr:
            if h[ele] == 1:
                k -= 1
                if k == 0:
                    return ele
        return ""
        