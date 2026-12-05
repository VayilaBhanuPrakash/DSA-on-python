class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        while numChildren > 0:
            rem = 8
            if numAdults >= 4:
                numAdults -= 4
            else:
                rem = 12 - numAdults
                numAdults = 0
            numChildren -= rem
            if numChildren < 0:
                return time
            time += 5
        return time
        