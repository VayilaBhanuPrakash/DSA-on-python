class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        while numAdults >= 4 and numChildren >= 8:
            numAdults -= 4
            numChildren -= 8
            time += 5
        if numChildren < 8:
            return time
        else:
            numChildren  += numAdults
        time += (numChildren // 12) * 5
        return time

        