class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for i in range(len(nums)):
            
            listsize = 1

            while i + listsize < len(nums):
                if nums[i] + nums[i + listsize] == target:
                    return [i, i + listsize]
                listsize += 1