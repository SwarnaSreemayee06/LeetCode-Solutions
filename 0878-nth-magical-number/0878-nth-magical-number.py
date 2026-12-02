from math import gcd

class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        lcm = a * b // gcd(a, b)          
        lo, hi = 1, n * min(a, b)        
        while lo < hi:
            mid = (lo + hi) // 2
            if mid // a + mid // b - mid // lcm >= n:   
                hi = mid                 
            else:
                lo = mid + 1              
        y = lo
        return y % 1000000007            