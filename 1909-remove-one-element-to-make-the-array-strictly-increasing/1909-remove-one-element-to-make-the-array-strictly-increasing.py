
class Solution:
    def canBeIncreasing(self, nums: List[int]) -> bool:

       
        if nums == sorted(nums) and len(set(nums)) == len(nums):
            return True

        
        for i in range(len(nums)):

            temp = nums[:i] + nums[i+1:]

            if temp == sorted(temp) and len(set(temp)) == len(temp):
                return True

        return False
