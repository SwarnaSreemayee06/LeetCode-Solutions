class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        k=True 
        l=[]
        for i in range(len(s)):
            for j in range(l[-1]+1 if l else 0,len(t)):
                if s[i]==t[j]:
                    l.append(j)
                    break
        return len(l)==len(s) and sorted(l)==l
            



        