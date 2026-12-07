class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        l = list(hamsters)
        if len(l) == 1:
            if l[0] ==  "H":
                return -1
            else:
                return 0
        res = 0
        for i in range(len(l)):
            if l[i] == "." or l[i] == 1:
                continue
            else:
                if i - 1 >= 0 and l[i - 1] == 1:
                    continue
                
                if i + 1 < len(l) and l[i + 1] == ".":
                    l[i + 1] = 1
                    res += 1
                elif i - 1 >= 0 and l[i - 1] == ".":
                    l[i - 1] = 1
                    res += 1
                else:
                    return -1
        return res
        

            


                



        