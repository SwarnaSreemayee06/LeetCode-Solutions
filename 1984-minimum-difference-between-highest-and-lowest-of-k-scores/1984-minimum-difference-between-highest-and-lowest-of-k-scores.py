class Solution:
    def minimumDifference(self, nums: list[int], k: int) -> int:
        n=sorted(nums)
        d=0
        w=n[:k]
        d=w[k-1]-w[0]
        x=0
        for i in range(k,len(n)):
            x=n[i]-n[i-k+1]
            d=min(x,d)
        return d

        