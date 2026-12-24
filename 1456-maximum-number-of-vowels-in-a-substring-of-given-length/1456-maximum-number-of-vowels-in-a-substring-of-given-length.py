class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        v = ('a', 'e', 'i', 'o', 'u')
        w = 0

        for i in s[:k]:
            if i in v:
                w += 1

        c = w

        for i in range(k, len(s)):

            if s[i-k] in v:
                w -= 1

            if s[i] in v:
                w += 1

            c = max(c, w)

        return c