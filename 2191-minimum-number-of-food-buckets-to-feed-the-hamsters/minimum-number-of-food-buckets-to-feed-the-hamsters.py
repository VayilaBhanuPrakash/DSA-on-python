class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        l = list(hamsters)
        if len(l) == 1:
            if l[0] ==  "H":
                return -1
            else:
                return 0
        res = 0
        index = -1
        for i in range(len(l)):
            if l[i] == "." or i == index:
                continue
            else:
                if i - 1 >= 0 and i - 1 == index:
                    continue
                elif i + 1 < len(l) and l[i + 1] == ".":
                    index = i + 1
                    res += 1
                elif i - 1 >= 0 and l[i - 1] == ".":
                    index = i - 1
                    res += 1
                else:
                    return -1
        return res
        

            


                



        