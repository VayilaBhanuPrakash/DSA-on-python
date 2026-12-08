class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        h1 = {}
        h2 = {}
        h = {}
        for i in range(len(nums)):
            if nums[i] not in h1:
                h1[nums[i]] = [i]
                h2[nums[i]] = [i]
                h[i] = 0
            else:
                h1[nums[i]].append(i)
                h2[nums[i]].append(i + h2[nums[i]][-1])
                h[i] = len(h1[nums[i]]) - 1
       
        def distance(arr, prefix, index, val):
            n = len(arr)
            if index == 0:
                return prefix[n - 1] - (val * n)
            if index == n - 1:
                return (val * n) - prefix[n - 1]
            
            left = (val * (index + 1) - prefix[index])
            right = (prefix[n - 1] - prefix[index]) - (val * (n - index - 1))
            return left + right
    
        res = [0] * len(nums)

        for i in range(len(nums)):
            res[i] = distance(h1[nums[i]], h2[nums[i]], h[i], i)
        return res
        