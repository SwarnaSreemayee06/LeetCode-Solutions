from collections import Counter

class Solution:
    def isPossibleDivide(self, nums: list[int], k: int) -> bool:
        if len(nums) % k != 0:
            return False

        counts = Counter(nums)

        for x in sorted(counts):
            groups = counts[x]
            if groups == 0:
                continue

            for value in range(x, x + k):
                if counts[value] < groups:
                    return False
                counts[value] -= groups

        return True