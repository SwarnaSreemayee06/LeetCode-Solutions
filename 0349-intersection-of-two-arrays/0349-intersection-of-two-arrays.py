class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        m=len(nums1)
        n=len(nums2)
        s=set()
        if m<n:
            for i in nums1:
                if i in nums2:
                    s.add(i)
        else:
            for i in nums2:
                if i in nums1:
                    s.add(i)
        return list(s)
        