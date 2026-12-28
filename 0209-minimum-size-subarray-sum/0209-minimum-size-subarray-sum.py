class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l = 0
        m = float('inf')
        w = 0
        for r in range(len(nums)):
            w += nums[r]

            while w >= target:
                m = min(m, r-l+1)
                w -= nums[l]
                l += 1

        return 0 if m == float('inf') else m