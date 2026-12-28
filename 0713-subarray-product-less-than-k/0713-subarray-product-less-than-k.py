class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        l = 0
        p = 1
        c = 0

        if k <= 1:
            return 0

        for r in range(len(nums)):
            p *= nums[r]

            while p >= k:
                p //= nums[l]
                l += 1
            c += r-l+1

        return c