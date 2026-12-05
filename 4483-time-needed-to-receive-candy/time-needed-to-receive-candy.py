class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        time = 0
        while numAdults >= 4 and numChildren >= 8:
            numAdults -= 4
            numChildren -= 8
            time += 5
        if numAdults < 4:
            numChildren  += numAdults
        else:
            return time
        while numChildren >= 12:
            numChildren -= 12
            time += 5
        return time
        