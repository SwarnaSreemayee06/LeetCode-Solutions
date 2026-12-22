class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        d={}
        e={}
        for i in ransomNote:
            d[i]=d.get(i,0)+1
        for j in magazine:
            e[j]=e.get(j,0)+1
        for ch in ransomNote:
            if ch not in magazine:
                return False
            else:
                if e[ch]<d[ch]:
                    return False 
        return True