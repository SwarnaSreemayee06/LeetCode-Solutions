class Solution:
    def reverseDegree(self, s: str) -> int:
        l=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
        X=0
        for x,y in enumerate(s,1):
            X+=(26-l.index(y))*x
        return X


        