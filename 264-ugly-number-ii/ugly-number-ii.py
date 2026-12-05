class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1] * n
        index2 = 0
        index3 = 0
        index5 = 0
        i = 1
        while i < n:
            index2_val = ugly[index2] * 2
            index3_val = ugly[index3] * 3
            index5_val = ugly[index5] * 5

            next_val = min(index2_val, index3_val, index5_val)

            if next_val == index2_val:
                index2 += 1
            if next_val == index3_val:
                index3 += 1
            if next_val == index5_val:
                index5 += 1
            
            ugly[i] = next_val
            i += 1
        return ugly[-1]
            
        