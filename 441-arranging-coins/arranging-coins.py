class Solution:
    def arrangeCoins(self, n: int) -> int:
        """i=1
        while n>i-1:
            n-=i
            i+=1
        return i-1"""
        i = 0
        j = n
        while i <= j:
            mid = i + (j - i) // 2
            midcoins = (mid * (mid + 1)) // 2
            if midcoins == n:
                return mid
            elif midcoins < n:
                i = mid + 1
            else:
                j = mid - 1
        return j


        