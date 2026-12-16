class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        result = []
        def backtrack(nums,index,result):
            if index == n:
                if nums[:] not in result:
                    result.append(nums[:])
                return
            
            for i in range(index, len(nums)):
                nums[index], nums[i] = nums[i], nums[index]
                backtrack(nums, index + 1,result)
                nums[index], nums[i] = nums[i], nums[index]
        
        backtrack(nums,0,result)

        return result
        
        