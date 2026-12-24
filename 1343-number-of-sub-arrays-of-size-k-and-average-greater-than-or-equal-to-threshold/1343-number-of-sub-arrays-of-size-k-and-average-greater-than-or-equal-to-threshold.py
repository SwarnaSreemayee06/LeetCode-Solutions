class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        w=sum(arr[:k])
        if (w/k)>=threshold:
            c=1
        else:
            c=0
        for i in range(k,len(arr)):
            w=w+arr[i]-arr[i-k]
            if (w/k)>=threshold:
                c+=1
        return c