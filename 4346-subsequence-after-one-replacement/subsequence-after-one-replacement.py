class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        zero = 0
        one = 0

        for ch in t:
            new_zero = zero
            new_one = one

            if zero < n and s[zero] == ch:
                new_zero = zero + 1

            if one < n and s[one] == ch:
                new_one = max(new_one, one + 1)

            if zero < n:
                new_one = max(new_one, zero + 1)

            zero = new_zero
            one = new_one

        return one == n