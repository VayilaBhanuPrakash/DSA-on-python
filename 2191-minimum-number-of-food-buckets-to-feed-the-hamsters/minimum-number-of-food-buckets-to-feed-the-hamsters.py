class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if len(hamsters) == 1:
            if hamsters[0] ==  "H":
                return -1
            else:
                return 0
        res = 0
        index = -1
        for i in range(len(hamsters)):
            if hamsters[i] == "." or i == index:
                continue
            else:
                if i - 1 >= 0 and i - 1 == index:
                    continue
                elif i + 1 < len(hamsters) and hamsters[i + 1] == ".":
                    index = i + 1
                    res += 1
                elif i - 1 >= 0 and hamsters[i - 1] == ".":
                    index = i - 1
                    res += 1
                else:
                    return -1
        return res
        

            


                



        