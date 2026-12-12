class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        x=0
        n=len(grid)
        a=[]
        l=[]
        for i in range(n):
            l=[]
            for j in range(n):
                l.append(grid[j][i])
            a.append(l)
        for l in a:
            x+=grid.count(l)
        return x



        