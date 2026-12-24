class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        w = sum(nums[0:k])
        m = w
        for i in range(k, len(nums)):
            w = w + nums[i] - nums[i-k]
            m = max(w, m)
        return m / k