class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h = Counter(arr)
        for ele in arr:
            if h[ele] == 1:
                k -= 1
                if k == 0:
                    return ele
        return ""
        