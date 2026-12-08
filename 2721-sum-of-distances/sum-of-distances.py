class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        h1 = {}
        h2 = {}
        for i in range(len(nums)):
            if nums[i] not in h1:
                h1[nums[i]] = [i]
                h2[nums[i]] = [i]
            else:
                h1[nums[i]].append(i)
                h2[nums[i]].append(i + h2[nums[i]][-1])
       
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
            arr = h1[nums[i]]
            left = 0
            right = len(arr) - 1
            while left <= right:
                mid = left + (right - left) // 2
                if arr[mid] == i:
                    index = mid
                    break
                elif arr[mid] < i:
                    left = mid + 1
                else:
                    right = mid - 1
            
            res[i] = distance(arr, h2[nums[i]], index, i)
        return res
        