class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        curr = 0

        for i in range(len(s)):
            x = ord(s[i]) - ord('a')

            curr += i - last[x]
            ans += curr

            last[x] = i

        return ans