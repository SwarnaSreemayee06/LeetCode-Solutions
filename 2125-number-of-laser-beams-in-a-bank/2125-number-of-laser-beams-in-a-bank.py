class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        y=0
        d={}
        l=[]
        x=0

        for i in bank:
            x=i.count('1')
            if x!=0:
                l.append(x)

        for i in range(len(l)-1):
            y+=l[i]*l[i+1]
        return y


            
        



        return x


        