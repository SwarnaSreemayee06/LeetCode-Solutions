class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        if k <= 0:
            return ""

        d= {}
        for i in arr:
            d[i] = d.get(i, 0) + 1

        u = 0
        for x, y in d.items():
            if y == 1:
                u += 1
                if u== k:
                    return x

        return ""