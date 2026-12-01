class Solution:
    def countKDifference(self, nums: list[int], k: int) -> int:
        x=0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if abs(nums[i]-nums[j])==k:
                    x+=1
        return x
        