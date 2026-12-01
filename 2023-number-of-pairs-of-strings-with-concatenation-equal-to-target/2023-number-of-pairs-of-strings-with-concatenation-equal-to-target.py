class Solution:
    def numOfPairs(self, nums: list[str], target: str) -> int:
        x=0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i!=j:
                    if nums[i]+nums[j]==target:
                        x+=1
        return x
        