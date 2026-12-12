class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        d=dict()
        x=dict()
        a=[]
        b=[]
        if len(word1)==len(word2):
            for i in word1:
                d[i]=d.get(i,0)+1
            for i in word2:
                x[i]=x.get(i,0)+1
            for i in d.values():
                a.append(i)
            for j in x.values():
                b.append(j)
            return d.keys()==x.keys() and sorted(a)==sorted(b)
        else:
            return False
            
            