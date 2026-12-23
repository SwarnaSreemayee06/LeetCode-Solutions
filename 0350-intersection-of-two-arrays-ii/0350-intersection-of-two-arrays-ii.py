class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        m={}
        n={}
        for i in nums1:
            m[i]=m.get(i,0)+1
        for j in nums2:
            n[j]=n.get(j,0)+1
        l=[]
        for x,y in m.items():
            if x in n:
                for k in range(min(y,n[x])):
                    l.append(x)
        return l 
        